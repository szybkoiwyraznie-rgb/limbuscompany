#!/usr/bin/env python3
"""Deploymenty misji (wzór SRW: ``srwy_mission_deployments.md``) — seria plików
``czytanki/deployment_<LANG>/``: dla **każdego etapu** lista fal przeciwników
oraz pełne karty tych przeciwników (statystyki, opis, umiejętności z mocami
monet, pasywki; Anomalie z częściami). Dane celowo się powtarzają między
etapami — czytanie bez przeszukiwania plików.

Pliki grupują etapy według kolejności fabuły (Prolog → Canto I–X → Intervallo
→ Noce Walpurgii → pozostałe wydarzenia), jak seria ``fabula_<LANG>``. Pule
jednostek części etapów pochodzą z tabel ``enemy``/``abnormality-unit`` (poza
proceduralnymi Lustrzanymi Lochami); fale z tabel ``battle-story`` (walka
fabularna). Lochy (E-099) z map ``dungeonMap``: walki węzłów z
``battle-dungeon`` (zwykli przeciwnicy) i ``battle-ab`` (Anomalie, bossowie),
wg pięter i sektorów, w etapie lochu (np. Loch D-02 = etap 1-11). Pozostałe
wiersze ``battle-ab`` rozdziałów głównych NIE używają id misji — ich id to
podrozdział + porządkowy numer spotkania, więc trafiają do sekcji „Spotkania
z Anomalią” danego rozdziału. Nazwy i opisy z ``Localize`` (mapowanie przez
pole ``nameID``); wersja PL z fallbackiem EN. Wydarzenia wyboru Anomalii —
tylko narracja (E-099).

Wiersze walk rozdziału 1 są przesunięte o +1 względem id misji (wiersz 10101 =
misja 1-2) — mapowanie przez kotwice skryptów ``TutorialRenewal_C_N``.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path, PurePosixPath

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.build_profiles import DEFENSE, coin_text, merged_levels, number
from tools.lcb_text import Texts, one_line, stage_label, to_markdown
from tools.localize import Snapshot
from tools.md_table_align import align_markdown_tables
from tools.static_data import StaticData, load_lenient

# Sin-affinity multiplier → (ResistText id, EN fallback); labels come from the reading language.
RESIST_NOTES = {2.0: ("resist_weak", "Fatal"), 1.5: ("resist_vulnerable", "Weak"), 0.75: ("resist_endure", "Endured"),
                0.5: ("resist_resist", "Ineff."), 0.25: ("resist_resist", "Ineff."), 0.0: ("resist_immune", "Immune")}

ROOT = Path(__file__).resolve().parent.parent
GAME = "Limbus Company"

# Rodziny proceduralne (Lochy Lustra i pochodne) — poza zakresem misji.
EXCLUDED = ("mirrordungeon", "schema-craft", "shadowenemy")

STORY_PART = re.compile(r"^a1c(\d+)p(\d+)$")
NUM_PART = re.compile(r"^(\d+)-(\d+)$")
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII",
         8: "VIII", 9: "IX", 10: "X"}

# Grupy plików serii (kolejność fabuły wg spisu Czytanki/fabula; tytuły z
# fabula_PL/00_spis_PL.md i tytułów StageNode). ``fams`` = klucze rodzin fal
# (StageNode* / storybattle* / abbattle*).
GROUPS: list[tuple[str, str, tuple[str, ...]]] = [
    ("01_prolog_PL.md", "Prolog", ("tutorialRenewal",)),
    ("02_canto_i_PL.md", "Canto I: Nieprzynależny", ("1-1",)),
    ("03_canto_ii_PL.md", "Canto II: Niekochająca", ("1-2",)),
    ("04_canto_iii_PL.md", "Canto III: Unikający", ("1-3",)),
    ("05_intervallo_i_hells_chicken_PL.md", "Intervallo I: Hell’s Chicken", ("91-3",)),
    ("06_canto_iv_PL.md", "Canto IV: Niezmienny", ("1-4",)),
    ("07_intervallo_ii_morze_PL.md", "Intervallo II: M.O.R.Z.E.", ("91-4",)),
    ("08_canto_v_PL.md", "Canto V: Uznana za zło",
     ("a1c5p1", "a1c5p2", "a1c5p3")),
    ("09_intervallo_iii_miracle_in_district_20_PL.md",
     "Intervallo III: Cud w Dystrykcie 20", ("91-5",)),
    ("10_walpurgis_2nd_night_PL.md", "2. Noc Walpurgii", ("91-6",)),
    ("11_intervallo_iii_yield_my_flesh_PL.md",
     "Intervallo III: Poświęcić ciało, by zmiażdżyć kości", ("91-7",)),
    ("12_canto_vi_PL.md", "Canto VI: Rozdarty", ("a1c6p1", "a1c6p2", "a1c6p3")),
    ("13_walpurgis_3rd_night_PL.md", "3. Noc Walpurgii", ("91-8", "wp3")),
    ("14_intervallo_iv_timekilling_time_PL.md",
     "Intervallo IV: Czas zabijania czasu", ("91-9", "tkt-re")),
    ("15_intervallo_iv_murder_on_the_warp_express_PL.md",
     "Intervallo IV: Morderstwo w Warp Expressie", ("91-10", "mowe", "mowe-re")),
    ("16_walpurgis_4th_night_PL.md", "4. Noc Walpurgii", ("91-11", "wp4")),
    ("17_canto_vii_PL.md", "Canto VII: Przebudzona",
     ("a1c7p1", "a1c7p2", "a1c7p3")),
    ("18_walpurgis_5th_night_PL.md", "5. Noc Walpurgii", ("91-13", "wp5")),
    ("19_intervallo_v_lcb_regular_check_up_PL.md",
     "Intervallo V: Okresowe badania LCB", ("91-14", "91-24")),
    ("20_intervallo_v_nocturnal_sweeping_PL.md",
     "Intervallo V: Nocne zamiatanie", ("night-cleanup-re",)),
    ("21_canto_viii_PL.md", "Canto VIII: Skazany na patrzenie",
     ("a1c8p1", "a1c8p2", "a1c8p3")),
    ("22_walpurgis_6th_night_PL.md", "6. Noc Walpurgii", ("91-17", "wp6")),
    ("23_intervallo_vi_spring_cultivation_PL.md",
     "Intervallo VI: Wiosenne szlify", ("91-19",)),
    ("24_8_5_ex_pilgrimage_of_compassion_PL.md",
     "8.5-EX: Pielgrzymka dobrej woli", ("91-20", "91-21")),
    ("25_canto_ix_PL.md", "Canto IX: Nierozerwana",
     ("a1c9p1", "a1c9p2", "a1c9p3")),
    ("26_walpurgis_8th_night_PL.md", "8. Noc Walpurgii", ("91-23", "wp8")),
    ("27_intervallo_vii_twining_threads_PL.md",
     "Intervallo VII: Splatanie nici", ("91-25",)),
    ("28_intervallo_vii_mnestic_experience_PL.md",
     "Intervallo VII: Pamięć doświadczeń", ("91-27",)),
    ("29_canto_x_PL.md", "Canto X: Obserwowany",
     ("a1c10p1", "a1c10p2", "a1c10p3")),
    ("30_walpurgis_10th_night_PL.md", "10. Noc Walpurgii", ("91-29", "wp10")),
]
MISC_SLUG = "31_inne_wydarzenia_PL.md"
MISC_TITLE = "Inne wydarzenia i pozostałe części"
COMMON_SLUG = "99_zestaw_wspolny_PL.md"
COMMON_TITLE = "Zestaw wspólny (`enemy.json`) — jednostki bez przypisanego etapu"

FAM_LABELS = {
    "tutorialRenewal": "Prolog",
    "common": "Zestaw wspólny (`enemy.json`)",
    "91-16": "Wydarzenie: Nowy Rok (`91-16`)",
}


def _rows_file(static: StaticData, rel: str) -> list[dict]:
    """Wiersze jednego pliku tabeli StaticData (puste pliki → [])."""
    path = static.root / rel
    if not path.is_file():
        return []
    doc = load_lenient(path.read_bytes())
    if isinstance(doc, list):
        payload = doc
    elif isinstance(doc, dict):
        payload = doc.get("list", [])
    else:
        payload = []
    return [row for row in payload if isinstance(row, dict)]


def _family_of(stem: str, prefix: str) -> str:
    """``enemy-a1c5p1`` → ``a1c5p1``; ``enemy91-4`` → ``91-4``; ``enemy`` → ``common``."""
    leaf = stem[len(prefix):]
    if leaf.startswith("-"):
        leaf = leaf[1:]
    return leaf or "common"


def _fam_label(fam: str) -> str:
    if fam in FAM_LABELS:
        return FAM_LABELS[fam]
    match = STORY_PART.match(fam)
    if match:
        canto = int(match.group(1))
        return f"Canto {ROMAN.get(canto, canto)} · część {int(match.group(2))} (`{fam}`)"
    # ``1-N`` = cały rozdział N (rozdziały 1–4 mają pojedynczą część etapów)
    match = re.match(r"^1-([1-4])$", fam)
    if match:
        canto = int(match.group(1))
        return f"Canto {ROMAN.get(canto, canto)} (`{fam}`)"
    return f"Część `{fam}`"


# ----------------------------------------------------------------- dane wej.
def _families(static: StaticData) -> dict[str, dict]:
    """family → flagi (``enemy``/``abnormality``), poza wykluczonymi."""
    out: dict[str, dict] = {}
    for path in static.files("enemy"):
        fam = _family_of(path.stem, "enemy")
        if any(x in fam for x in EXCLUDED):
            continue
        out.setdefault(fam, {})["enemy"] = True
    for path in static.files("abnormality-unit"):
        fam = _family_of(path.stem, "abnormality-unit")
        if any(x in fam for x in EXCLUDED):
            continue
        out.setdefault(fam, {})["abnormality"] = True
    return out


def _stage_rows(texts: Texts, fam: str) -> list[dict]:
    if fam == "tutorialRenewal":
        name = "StageNode1-0.json"
    elif fam[0].isdigit():
        name = f"StageNode{fam}.json"
    else:
        name = f"StageNode-{fam}.json"
    if name not in texts.snapshot.files[texts.lang]:
        return []
    return texts.table(name)


def _stage_fam_map(texts: Texts) -> dict[int, str]:
    """stage id → część etapów wg plików ``StageNode*`` ('1-0' → Prolog)."""
    out: dict[int, str] = {}
    for name in texts.names():
        stem = PurePosixPath(name).stem
        if "/" in name or not stem.startswith("StageNode"):
            continue
        leaf = stem[len("StageNode"):]
        if leaf.startswith("-"):
            leaf = leaf[1:]
        fam = "tutorialRenewal" if leaf == "1-0" else leaf
        for row in texts.table(name):
            sid = int(row.get("id", 0) or 0)
            if sid:
                out.setdefault(sid, fam)
    return out


def _all_waves(static: StaticData, stage_fam: dict[int, str],
               dungeon_ab: frozenset[int] = frozenset()) -> dict[int, dict]:
    """misja → ``{"waves": [...], "fam": …, "dungeons": [...]}``; spotkania
    z Anomaliami głównych rozdziałów idą do lochów (``_dungeons``) albo do
    osobnych pul (``_ab_pools``). ``dungeon_ab`` = wiersze ``battle-ab``
    użyte na mapach lochów — bez własnego etapu nie tworzą pseudo-etapu."""
    out: dict[int, dict] = {}
    remap = _story_mission_remap(static)
    # 1) walki fabularne: id wiersza = id misji (rozdział 1: przesunięte o +1)
    for path in static.files("battle-story"):
        fam = _family_of(path.stem, "storybattle")
        if path.stem == "stage_Tutorial":
            fam = "tutorialRenewal"
        for row in _rows_file(static, f"battle-story/{path.name}"):
            if not row.get("waveList") or row.get("id") is None:
                continue
            sid = remap.get(int(row["id"]), int(row["id"]))
            rec = out.setdefault(sid, {"waves": [], "fam": stage_fam.get(sid, fam),
                                       "dungeons": []})
            rec["waves"] += row["waveList"]
    # 2) walki z Anomaliami wydarzeń: przypisane po id etapu (jak dotąd);
    #    rozdziały główne — lochy (mapy) albo pule rozdziałów.
    for path in static.files("battle-ab"):
        fam = _family_of(path.stem, "abbattle")
        rows = [r for r in _rows_file(static, f"battle-ab/{path.name}")
                if r.get("waveList") and r.get("id") is not None]
        for row in rows:
            sid = int(row["id"])
            if _ab_chapter(sid) is not None or sid in out:  # walka fabularna wygrywa
                continue
            if sid in dungeon_ab and sid not in stage_fam:  # tylko węzeł lochu
                continue
            out[sid] = {"waves": row["waveList"],
                        "fam": stage_fam.get(sid, fam), "dungeons": []}
    return out


def _ab_pools(static: StaticData, dungeon_ab: frozenset[int] = frozenset()) -> dict[int, list]:
    """rozdział → spotkania z Anomaliami spoza map lochów (kolejność wg id)."""
    pools: dict[int, list] = {}
    for path in static.files("battle-ab"):
        rows = [r for r in _rows_file(static, f"battle-ab/{path.name}")
                if r.get("waveList") and r.get("id") is not None]
        for row in rows:
            sid = int(row["id"])
            ch = _ab_chapter(sid)
            if ch is None or sid in dungeon_ab:
                continue  # wydarzenia → _all_waves; węzły map → _dungeons
            pools.setdefault(ch, []).append(
                {"ord": sid % 100, "waves": row["waveList"],
                 "fam": CHAPTER_FAM[ch]})
    for recs in pools.values():
        recs.sort(key=lambda r: r["ord"])
    return pools


CHAPTER_FAM = {1: "1-1", 2: "1-2", 3: "1-3", 4: "1-4", 5: "a1c5p1", 6: "a1c6p1",
               7: "a1c7p1", 8: "a1c8p1", 9: "a1c9p1", 10: "a1c10p1"}
ANCHOR_RE = re.compile(r"TutorialRenewal_(\d+)_(\d+)")


def _row_anchors(row: dict) -> list[tuple[int, int]]:
    """Kotwice misji ze skryptów ``TutorialRenewal_C_N`` wiersza walki."""
    scripts = row.get("stageScriptList") or []
    if isinstance(scripts, str):
        try:
            scripts = json.loads(scripts)
        except Exception:
            scripts = [scripts]
    out = []
    for script in scripts or []:
        match = ANCHOR_RE.search(str(script))
        if match:
            out.append((int(match.group(1)), int(match.group(2))))
    return out


def _anchor_mission(chapter: int, number: int) -> int:
    """Kotwica ``TutorialRenewal_C_N`` → id misji (``1CCNN``)."""
    return (100 + chapter) * 100 + number


def _ab_chapter(sid: int) -> int | None:
    """Rozdział z id wiersza battle-ab (``1CCNN`` / loch rozdz. 1 = ``1001NN``)."""
    text = str(sid)
    if len(text) == 5 and text[0] == "1" and text[1:3].isdigit():
        return int(text[1:3])
    if 100100 <= sid <= 100199:
        return 1
    return None


def _story_mission_remap(static: StaticData) -> dict[int, int]:
    """id wiersza battle-story → id misji; dla plików z kotwicami niepasującymi
    do id (rozdział 1) stosuje wspólne przesunięcie także dla wierszy bez kotwic."""
    remap: dict[int, int] = {}
    for path in static.files("battle-story"):
        rows = [r for r in _rows_file(static, f"battle-story/{path.name}")
                if r.get("waveList") and r.get("id") is not None]
        anchored = [(int(r["id"]), _anchor_mission(*_row_anchors(r)[0]))
                    for r in rows if _row_anchors(r)]
        if not anchored:
            continue
        offsets = {mission - rid for rid, mission in anchored}
        if len(offsets) == 1 and offsets != {0}:
            off = offsets.pop()
            for r in rows:
                remap[int(r["id"])] = int(r["id"]) + off
        else:
            for rid, mission in anchored:
                remap[rid] = mission
    return remap


# Węzły map lochów z walką: typ węzła → (tabela walk, etykieta). Zwykłe i trudne
# walki = ``battle-dungeon``; Anomalie i bossowie = ``battle-ab``.
DUNGEON_BATTLES = {
    "battle": ("battle-dungeon", "Walka"),
    "hard_battle": ("battle-dungeon", "Trudna walka"),
    "ab_battle": ("battle-ab", "Walka z Anomalią"),
    "hard_ab_battle": ("battle-ab", "Trudna walka z Anomalią"),
    "boss": ("battle-ab", "Walka z bossem"),
}
ENTRANCE_RE = re.compile(r"^S(\d)(\d\d)B$")
# Lochy wydarzeń, których id (``91XXYY``) wskazuje inną część niż ta, do której
# należą (nazwy z ``DungeonName_Event``): 911501 = loch 5.5 (trudny),
# 911801 = powtórka lochu 6.5.
DUNGEON_FAM = {911501: "91-7", 911801: "tkt-re"}


def _battle_rows(static: StaticData, folder: str) -> dict[int, dict]:
    out: dict[int, dict] = {}
    for path in static.files(folder):
        for row in _rows_file(static, f"{folder}/{path.name}"):
            if row.get("id") is not None:
                out.setdefault(int(row["id"]), row)
    return out


def _dungeon_maps(static: StaticData) -> list[tuple[str, dict]]:
    """(plik, wiersz ``dungeonMap``) — każdy loch raz, kolejność plików."""
    seen: set[int] = set()
    out = []
    for path in static.files("dungeonMap"):
        for row in _rows_file(static, f"dungeonMap/{path.name}"):
            did = int(row.get("id", 0) or 0)
            if did and did not in seen and row.get("floors"):
                seen.add(did)
                out.append((path.stem, row))
    return out


def _dungeon_ab_ids(static: StaticData) -> frozenset[int]:
    """Id wierszy ``battle-ab`` użytych w lochach: węzły map i walki
    uruchamiane przez wydarzenia lochu (np. 100112 z „Ludzkiej Ofiary”)."""
    out = set()
    events = _choice_events(static)
    in_dungeon = _battle_rows(static, "battle-dungeon")
    for stem, row in _dungeon_maps(static):
        for floor in row["floors"]:
            for sector in floor.get("sectors") or []:
                for node in sector.get("nodes") or []:
                    kind = str(node.get("encounter", "")).lower()
                    eid = int(node.get("encounterId", 0) or 0)
                    if DUNGEON_BATTLES.get(kind, ("",))[0] == "battle-ab":
                        out.add(eid)
                    elif kind == "event":
                        for entry in _event_chain(events, eid, stem):
                            for _, _, battles in entry["branches"]:
                                out.update(b for b in battles if b not in in_dungeon)
    return frozenset(out)


# ----------------------------------------------------------------- wydarzenia lochów
def _choice_events(static: StaticData) -> dict[int, list[tuple[str, dict]]]:
    """id → [(plik, wiersz)] z ``abnormality-event`` (struktura wydarzeń wyboru:
    opcje/wyniki, ``nextEventID``, ``nextBattleID``)."""
    out: dict[int, list[tuple[str, dict]]] = {}
    for path in static.files("abnormality-event"):
        for row in _rows_file(static, f"abnormality-event/{path.name}"):
            try:
                out.setdefault(int(row["id"]), []).append((path.stem, row))
            except (KeyError, TypeError, ValueError):
                continue
    return out


def _pick_event(events: dict[int, list[tuple[str, dict]]], eid: int, map_stem: str) -> dict | None:
    """Wiersz wydarzenia; przy duplikatach — z pliku części mapy (``…-a1c5p3``)."""
    rows = events.get(eid) or []
    if not rows:
        return None
    leaf = _family_of(map_stem, "dungeonMap")
    for stem, row in rows:
        if leaf != "common" and stem.endswith(leaf):
            return row
    return rows[0][1]


def _links(obj: object) -> tuple[list[int], list[int]]:
    """(``nextEventID``, ``nextBattleID``) > 0 w kolejności dokumentu."""
    events: list[int] = []
    battles: list[int] = []

    def walk(node: object) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                if key in ("nextEventID", "nextBattleID") and isinstance(value, int):
                    bucket = events if key == "nextEventID" else battles
                    if value > 0 and value not in bucket:
                        bucket.append(value)
                else:
                    walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(obj)
    return events, battles


def _event_branches(row: dict) -> list[tuple[object, list[int], list[int]]]:
    """Gałęzie wydarzenia: (klucz, dalsze wydarzenia, walki). Klucz = numer
    opcji (``EVENT``) albo ``success``/``failure`` (``COIN_EVENT``)."""
    out = []
    action = row.get("actionEvent") or {}
    for opt in sorted(action.get("eachOptionList") or [], key=lambda o: int(o.get("index", 0) or 0)):
        out.append((int(opt.get("index", 0) or 0), *_links(opt)))
    personality = row.get("personalityEvent") or {}
    for res in personality.get("eventResults") or []:
        out.append((str(res.get("eventResult", "")).lower(), *_links(res)))
    return out


def _event_chain(events: dict[int, list[tuple[str, dict]]], start: int, map_stem: str) -> list[dict]:
    """Wydarzenie węzła i wszystkie dalsze (przez ``nextEventID``), każde raz."""
    out: list[dict] = []
    seen: set[int] = set()

    def visit(eid: int, parent: tuple[int, object] | None) -> None:
        if eid in seen:
            return
        seen.add(eid)
        row = _pick_event(events, eid, map_stem)
        if row is None:
            return
        kind = row.get("eventType") or ("COIN_EVENT" if row.get("personalityEvent") else "EVENT")
        entry = {"id": eid, "type": kind, "parent": parent,
                 "branches": _event_branches(row)}
        out.append(entry)
        for key, nexts, _ in entry["branches"]:
            for nxt in nexts:
                visit(nxt, (eid, key))

    visit(start, None)
    return out


def _dungeon_node_titles(texts: Texts) -> dict[int, dict[str, str]]:
    """loch → {id węzła → nazwa pomieszczenia} z ``DungeonNode*``."""
    out: dict[int, dict[str, str]] = {}
    for row in texts.family("DungeonNode"):
        try:
            did = int(row["id"])
        except (KeyError, TypeError, ValueError):
            continue
        titles = out.setdefault(did, {})
        for node in row.get("stageList") or []:
            title = one_line(to_markdown(node.get("title")))
            if title and node.get("id") is not None:
                titles.setdefault(str(node["id"]), title)
    return out


def _dungeon_host(static: StaticData, texts: Texts, stage_fam: dict[int, str],
                  meta: dict, did: int, map_stem: str) -> tuple[int | None, str]:
    """Etap, w którym rozgrywa się loch (albo None), i część etapów.

    1) ``entranceStory`` ``S<rozdział><nr>B`` → etap ``1RRNN`` (1-11, 2-19…);
    2) loch rozdziału głównego, a część z nazwy pliku mapy ma jeden etap
       (``a1c7p3`` → 7-36);
    3) etap części z miejscem „…던전” (KR ``StageNode``, np. 5.5-12)."""
    match = ENTRANCE_RE.match(str(meta.get("entranceStory") or ""))
    if match:
        sid = (100 + int(match.group(1))) * 100 + int(match.group(2))
        if sid in stage_fam:
            return sid, stage_fam[sid]
    leaf = _family_of(map_stem, "dungeonMap")
    stages = sorted(sid for sid, fam in stage_fam.items() if fam == leaf)
    if did < 900000 and len(stages) == 1:
        return stages[0], leaf
    text = str(did)
    fam = DUNGEON_FAM.get(did) or (f"91-{int(text[2:4])}" if len(text) == 6 and text.startswith("91")
                                   else leaf)
    if "kr" in texts.snapshot.files:
        kr = Texts(texts.snapshot, "kr")
        for row in _stage_rows(kr, fam):
            if "던전" in str(row.get("place") or ""):
                sid = int(row.get("id", 0) or 0)
                if sid in stage_fam:
                    return sid, stage_fam[sid]
    return None, fam


def _dungeons(static: StaticData, texts: Texts, stage_fam: dict[int, str]) -> list[dict]:
    """Lochy z map ``dungeonMap``: walki węzłów (piętro, sektor, typ, fale)."""
    meta = _battle_rows(static, "dungeon")
    tables = {folder: _battle_rows(static, folder)
              for folder in ("battle-dungeon", "battle-ab", "battle-story")}
    events = _choice_events(static)
    titles = _dungeon_node_titles(texts)
    names = {}
    for row in texts.family("DungeonName"):
        try:
            names[int(row["id"])] = one_line(to_markdown(row.get("name")))
        except (KeyError, TypeError, ValueError):
            continue
    out = []
    for stem, row in _dungeon_maps(static):
        did = int(row["id"])
        floors = row["floors"]
        battles: list[dict] = []
        steps: list[dict] = []
        event_battles: dict[int, list] = {}
        for fi, floor in enumerate(floors, 1):
            for sector in floor.get("sectors") or []:
                nodes = list(sector.get("nodes") or [])
                ids = {str(n.get("id")) for n in nodes}
                # węzły sektora połączone ze sobą = łańcuch (po kolei), nie wybór
                chain = any(str(a.get("nodeId")) in ids for n in nodes
                            for a in n.get("adjacentNode") or [])
                for vi, node in enumerate(nodes, 1):
                    kind = str(node.get("encounter", "")).lower()
                    place = {"floor": fi, "floors": len(floors),
                             "sector": int(sector.get("sectorNumber", 0) or 0),
                             "variant": (1, 1) if chain else (vi, len(nodes)),
                             "title": titles.get(did, {}).get(str(node.get("id")))}
                    if kind == "event":
                        entries = _event_chain(events, int(node.get("encounterId", 0) or 0), stem)
                        if not entries:
                            continue
                        for entry in entries:
                            for _, _, bids in entry["branches"]:
                                for bid in bids:
                                    battle = next((tables[f][bid] for f in tables if bid in tables[f]
                                                   and tables[f][bid].get("waveList")), None)
                                    if battle:
                                        event_battles.setdefault(bid, battle["waveList"])
                        steps.append({"kind": "event", **place, "chain": entries})
                        continue
                    if kind not in DUNGEON_BATTLES:
                        continue
                    folder, label = DUNGEON_BATTLES[kind]
                    battle = tables[folder].get(int(node.get("encounterId", 0) or 0))
                    if not battle or not battle.get("waveList"):
                        continue
                    step = {"kind": "battle", **place, "label": label, "waves": battle["waveList"]}
                    battles.append(step)
                    steps.append(step)
        if not battles and not steps:
            continue
        host, fam = _dungeon_host(static, texts, stage_fam, meta.get(did, {}), did, stem)
        out.append({"id": did, "host": host, "fam": fam, "name": names.get(did, ""),
                    "battles": battles, "steps": steps, "event_battles": event_battles})
    return out


def _uid2static(static: StaticData) -> dict[int, tuple[str, dict]]:
    """unit id → (rodzaj, wiersz statystyk) z tabel enemy/abnormality-unit/part."""
    out: dict[int, tuple[str, dict]] = {}
    for folder, kind in (("enemy", "wrogowie"), ("abnormality-unit", "anomalia"),
                         ("abnormality-part", "część")):
        for path in static.files(folder):
            for row in _rows_file(static, f"{folder}/{path.name}"):
                uid = row.get("id")
                if uid is not None:
                    out.setdefault(int(uid), (kind, row))
    return out


HANGUL = re.compile(r"[\uac00-\ud7a3]")
RESULT_LOG_ID = re.compile(r"^(\d+)_.*?(success|failure)_(\d+)_(\d+)$")


def _unit_events(static: StaticData, uid2static: dict[int, tuple[str, dict]]) -> dict[int, list[int]]:
    """unit id → id wydarzeń wyboru (``AbEvents``) w kolejności danych gry.

    Indeks: ``abnormalityEventList`` wiersza walki (``battle-ab``,
    ``battle-story``). Wydarzenie trafia do jednostki, której id to
    ``id_wydarzenia // 100`` (``800101`` → ``8001``) lub ``// 10000``
    (``12880101`` → ``1288``); gdy takiej jednostki w walce nie ma — do
    pierwszej Anomalii walki."""
    out: dict[int, list[int]] = {}
    for folder in ("battle-ab", "battle-story"):
        for path in static.files(folder):
            for row in _rows_file(static, f"{folder}/{path.name}"):
                events = row.get("abnormalityEventList") or []
                if not events:
                    continue
                units: list[int] = []
                for wave in row.get("waveList") or []:
                    for bucket in ("unitList", "subUnitList"):
                        for unit in wave.get(bucket) or []:
                            uid = int(unit.get("unitID", 0) or 0)
                            if uid and uid not in units:
                                units.append(uid)
                abnormal = [u for u in units if uid2static.get(u, ("",))[0] == "anomalia"] or units[:1]
                for raw in events:
                    try:
                        eid = int(raw)
                    except (TypeError, ValueError):
                        continue
                    targets = [u for u in units if u in (eid // 100, eid // 10000)] or abnormal[:1]
                    for uid in targets:
                        bucket = out.setdefault(uid, [])
                        if eid not in bucket:
                            bucket.append(eid)
    return out


def _ab_event_maps(texts: Texts) -> tuple[dict[int, dict], dict[tuple[int, str, int], list[str]]]:
    """id → wiersz ``AbEvents*``; (id, success|failure, nr) → komunikaty
    ``AbEventsResultLog*`` (``800101_whitesnow_success_1_1``)."""
    events: dict[int, dict] = {}
    for name in texts.names():
        if "/" in name or not name.startswith("AbEvents") or name.startswith("AbEventsResultLog"):
            continue
        for row in texts.table(name):
            try:
                events.setdefault(int(row["id"]), row)
            except (KeyError, TypeError, ValueError):
                continue
    logs: dict[tuple[int, str, int], list[str]] = {}
    for row in texts.family("AbEventsResultLog"):
        match = RESULT_LOG_ID.match(str(row.get("id", "")))
        if match:
            key = (int(match.group(1)), match.group(2), int(match.group(3)))
            logs.setdefault(key, []).append(row.get("content") or "")
    return events, logs


SINNER_MARK = re.compile(r"\[\{0\}\]|\{0\}")
# Odmiana „Grzesznik” w miejscu ``{0}`` (heurystyka po sąsiednich słowach).
SINNER = {"M": "Grzesznik", "D": "Grzesznika", "C": "Grzesznikowi", "Ms": "Grzeszniku"}
SINNER_PREP = {"ku": "C", "po": "Ms", "przy": "Ms", "o": "Ms"}
SINNER_PREP_GEN = {"na", "do", "od", "dla", "u", "w", "z", "ze", "przez", "poza", "bez", "obok",
                   "wokół", "koło", "spod", "zza", "wobec", "naprzeciw"}
SINNER_DATIVE_PREV = {"wręczył", "wręcza", "wręczając", "wręczyła", "oddaje", "oddał", "nalewa",
                      "nalał", "pomagając", "kazaliśmy", "kazał", "dał", "daje", "podał",
                      "powiedzieliśmy", "się", "go", "ją", "je"}
SINNER_NOM_PREV = {"gdy", "że", "ale", "lecz", "a", "i", "czy", "może", "końcu", "potem", "wreszcie",
                   "ledwie", "ledwo", "nim", "naturalnie", "cudem", "jakby", "zanim", "kiedy", "bo",
                   "więc", "to", "chwili", "nagle", "wtedy", "też", "również", "tymczasem"}
SINNER_VERB = re.compile(r"^[a-ząćęłńóśźż]+(ł|ła|ło|li|ły|uje|ują|aje|ają|a|i|ie|y)$")


def _sinner_case(before: str, after: str) -> str:
    """Przypadek dla ``{0}``: mianownik po granicy zdania/spójniku, inaczej
    dopełniacz (biernik ma tę samą formę), celownik/miejscownik po
    przyimkach i czasownikach z listy."""
    prev_m = re.search(r"([\wąćęłńóśźżĄĆĘŁŃÓŚŹŻ]+)\W*$", before)
    if not before.strip() or re.search(r"[.!?…\"'”“„:;\-—]\s*$", before) or re.search(r",\s*$", before):
        return "M"
    prev = prev_m.group(1).lower() if prev_m else ""
    if prev in SINNER_PREP:
        return SINNER_PREP[prev]
    if prev in SINNER_PREP_GEN:
        return "D"
    if prev in SINNER_DATIVE_PREV:
        return "C"
    if prev in SINNER_NOM_PREV:
        return "M"
    if prev.endswith("emu"):
        return "C"
    if prev.endswith("ego"):
        return "D"
    next_m = re.match(r"\s*([^\s.,;:!?…]+)", after)
    nxt = next_m.group(1) if next_m else ""
    if len(nxt) >= 4 and SINNER_VERB.match(nxt) and not nxt.endswith(("nie", "wie")):
        return "M"
    return "D"


def _sinner_text(text: str) -> str:
    """``{0}`` → „Grzesznik” bez imienia; „Grzesznik(a) {0}” → „Grzesznik(a)”."""
    text = re.sub(r"(Grzesznik(?:a|owi|iem|u)?)\s+(?:\[\{0\}\]|\{0\})", r"\1", text)
    out, last = [], 0
    for match in SINNER_MARK.finditer(text):
        before = text[:match.start()]
        word = SINNER[_sinner_case(before, text[match.end():])]
        out += [text[last:match.start()], word]
        last = match.end()
    out.append(text[last:])
    return "".join(out)


def _action_event_map(texts: Texts) -> dict[int, dict]:
    """id → wiersz ``ActionEvents*`` (wydarzenia z opcjami: name/subDesc/desc/
    options[message, messageDesc, result])."""
    out: dict[int, dict] = {}
    for row in texts.family("ActionEvents"):
        try:
            out.setdefault(int(row["id"]), row)
        except (KeyError, TypeError, ValueError):
            continue
    return out


def _event_text(renderer: "Renderer", text: object, lang: str) -> str:
    """Tekst wydarzenia; ``{0}`` (Grzesznik wybrany do testu) → „Grzesznik”
    w odpowiedniej formie, bez znacznika imienia (E-099)."""
    out = renderer.kw(text)
    return _sinner_text(out) if lang == "pl" else SINNER_MARK.sub("the Sinner", out)


def _narration(text: str) -> str:
    """Akapity bez cytatu „>”; pojedyncze złamania wiersza zachowane."""
    paragraphs = [p.strip("\n") for p in re.split(r"\n\s*\n", text)]
    return "\n\n".join("  \n".join(ln.rstrip() for ln in p.split("\n")) for p in paragraphs if p.strip())


def _diary(text: str) -> str:
    """Wiersze dziennika obserwacji: jedno ``\n`` na wiersz, bez wolnych wierszy (E-141).

    Teksty przewodników w grze używają wymiennie pojedynczego ``\n`` i pustej
    linii między zdaniami; w Czytance każdy wiersz stoi w nowej linii bez
    wolnego wiersza — tak jak w fabule (polecenie właściciela).
    """
    lines = (ln.strip() for ln in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"))
    return "\n".join(ln for ln in lines if ln)


UNUSED_NOTE = re.compile(r"^\s*(unused text|nieużywany tekst|tekst nieużywany|nieużywany wybór)\s*$", re.IGNORECASE)


# zaślepka deweloperska „subDesc가 뭘까?” — także w przekładzie („Czym jest subDesc?”, E-123)
PLACEHOLDER_NOTE = re.compile(r"\bsubDesc\b")


def _clean(text: str) -> str:
    """Tekst narracji bez roboczych notatek (KR „subDesc가 뭘까?” i jej przekład, „UNUSED TEXT”)."""
    return ("" if not text or HANGUL.search(text) or UNUSED_NOTE.match(text) or PLACEHOLDER_NOTE.search(text)
            else text)


def _meaningful_title(title: str, unit_name: str = "") -> str:
    """Tytuł wydarzenia bez roboczych etykiet (KR „백설선택지1”, CamelCase, nazwa karty)."""
    if (not title or title in ("-", unit_name) or HANGUL.search(title)
            or re.fullmatch(r"[A-Z][a-z]+(?:[A-Z][a-z]+)+", title)):
        return ""
    return title


def _chain_lines(out: list[str], renderer: "Renderer", lang: str, chain: list[dict],
                 action_loc: dict[int, dict], events_loc: dict[int, dict], first_head,
                 battles: dict[int, list] | None = None, waves_out=None,
                 omen: str | None = None) -> None:
    """Wydarzenie i jego ciągi dalsze — sama narracja (E-099/E-100/E-102).

    ``EVENT`` (``ActionEvents*``): zapowiedź, opis, „Wybór N” z narracją wyniku;
    ``COIN_EVENT`` (``AbEvents*``): zapowiedź, opis, pytanie, Sukces/Porażka.
    Bez opisów efektów (``messageDesc``) i bez id. ``first_head(nazwa)`` daje
    nagłówek pierwszego wydarzenia; ``omen`` zastępuje jego zapowiedź (np.
    ``prevDesc`` z ``AbEvents`` dla wydarzeń wyboru Anomalii). Walki wynikające
    z wyboru (``battles``) wypisuje ``waves_out(out, fale)``."""
    battles = battles or {}
    text = lambda value: _clean(_event_text(renderer, value, lang))  # noqa: E731
    names: dict[int, str] = {}
    options: dict[int, list] = {}
    for entry in chain:
        if entry["type"] == "COIN_EVENT":
            row = events_loc.get(entry["id"]) or {}
            title = _meaningful_title(one_line(text(row.get("title"))))
        else:
            row = action_loc.get(entry["id"]) or {}
            title = _meaningful_title(one_line(text(row.get("name"))))
            options[entry["id"]] = row.get("options") or []
        names[entry["id"]] = title
    for k, entry in enumerate(chain):
        eid = entry["id"]
        if k == 0:
            # wydarzenie bez nazwy (robocza etykieta KR) → nazwa z jego ciągu dalszego
            head = first_head(names[eid] or next((n for n in names.values() if n), ""))
        else:
            pid, key = entry["parent"]
            if key == "success":
                after = "po sukcesie"
            elif key == "failure":
                after = "po porażce"
            else:
                opts = options.get(pid) or []
                msg = one_line(text(opts[key].get("message"))) if isinstance(key, int) and key < len(opts) else ""
                after = f"po wyborze „{msg}”" if msg else "dalej"
            head = (f"**{names[eid]} — ciąg dalszy**" if names[eid] else "**Ciąg dalszy wydarzenia**") + f" *({after})*"
        out += [head, ""]
        branches = {key: (nexts, bids) for key, nexts, bids in entry["branches"]}

        def tail(key: object, label: str) -> None:
            nexts, bids = branches.get(key, ([], []))
            for bid in bids:
                if bid in battles and waves_out:
                    out.extend([f"*{label}*", ""])
                    waves_out(out, battles[bid])
            for nxt in nexts:
                if nxt in names:
                    label_next = f"{names[nxt]} (ciąg dalszy poniżej)" if names[nxt] else "ciąg dalszy poniżej"
                    out.extend([f"*Dalej: {label_next}.*", ""])

        if k == 0 and omen is not None:
            prev = text(omen)
        elif k == 0:
            prev = text((events_loc.get(eid) or {}).get("prevDesc") if entry["type"] == "COIN_EVENT"
                        else (action_loc.get(eid) or {}).get("subDesc"))
        else:
            prev = ""
        if prev:
            out += ["*Zapowiedź:* " + _narration(prev), ""]
        if entry["type"] == "COIN_EVENT":
            row = events_loc.get(eid) or {}
            desc = text(row.get("eventDesc"))
            if desc:
                out += [_narration(desc), ""]
            behave = text(row.get("behaveDesc"))
            if behave:
                out += ["*Wybór:* " + _narration(behave), ""]
            for kind, lbl in (("success", "Sukces"), ("failure", "Porażka")):
                for body in row.get(f"{kind}Desc") or []:
                    body = text(body)
                    if body:
                        out += [f"*{lbl}:* " + _narration(body), ""]
                tail(kind, f"Walka po {'sukcesie' if kind == 'success' else 'porażce'}:")
            continue
        row = action_loc.get(eid) or {}
        desc = text(row.get("desc"))
        if desc:
            out += [_narration(desc), ""]
        for i, opt in enumerate(row.get("options") or []):
            msg = one_line(text(opt.get("message")))
            out += [f"**Wybór {i + 1}:** {msg}" if msg else f"**Wybór {i + 1}**", ""]
            results = [text(r) for r in opt.get("result") or []]
            results = [r for r in results if r]
            for j, body in enumerate(results, 1):
                prefix = f"*Wynik {j}:* " if len(results) > 1 else ""
                out += [prefix + _narration(body), ""]
            tail(i, "Walka po tym wyborze:")


def _render_events(out: list[str], renderer: "Renderer", event_ids: list[int],
                   events: dict[int, dict], logs: dict, lang: str, heading: str,
                   unit_name: str = "", action: dict[int, dict] | None = None,
                   static_events: dict[int, list[tuple[str, dict]]] | None = None) -> None:
    """Punkty wyboru — fabularne wydarzenia wyboru Anomalii.

    Lista ``abnormalityEventList`` walki miesza dwa rodzaje (E-102): wydarzenia
    z testem monet (``COIN_EVENT``, tekst w ``AbEvents*``) i wydarzenia z
    wyborami (``EVENT`` wg ``abnormality-event``, tekst w ``ActionEvents*``,
    zapowiedź ``prevDesc`` w ``AbEvents*``, np. 800201 Kalendarza Zagłady).
    Ciągi dalsze (``nextEventID``) pod wydarzeniem, z którego wynikają.

    Tylko narracja (decyzja właściciela, E-099): bez id technicznych, bez
    cytatów „>”, „Grzesznik” zamiast znacznika imienia, bez komunikatów
    efektów sukcesu/porażki (``AbEventsResultLog``) i opisów opcji
    (``messageDesc``)."""
    action = action or {}
    static_events = static_events or {}

    def kind(eid: int) -> str | None:
        rows = static_events.get(eid)
        if rows:
            row = rows[0][1]
            return "EVENT" if row.get("eventType") == "EVENT" or row.get("actionEvent") else "COIN_EVENT"
        return "COIN_EVENT" if eid in events else ("EVENT" if eid in action else None)

    def chain_of(eid: int) -> list[dict]:
        if eid in static_events:
            chain = _event_chain(static_events, eid, "")
        else:
            chain = [{"id": eid, "type": kind(eid), "parent": None, "branches": []}]
        for entry in chain:
            entry["type"] = kind(entry["id"]) or entry["type"]
        return chain

    def localized(eid: int) -> bool:
        return eid in (events if kind(eid) == "COIN_EVENT" else action)

    listed = [eid for eid in event_ids if isinstance(eid, int) and kind(eid)]
    follow = {e["id"] for eid in listed for e in chain_of(eid)[1:]}
    chains = [chain_of(eid) for eid in listed if eid not in follow and localized(eid)]
    if not chains:
        return
    out += [f"{heading} Punkty wyboru (wydarzenia wyboru)", "",
            "*Zapowiedź pojawia się w walce, zanim wydarzenie się zacznie.*"
            if lang == "pl" else "*The omen appears in battle before the event starts.*", ""]
    for number, chain in enumerate(chains, 1):
        eid = chain[0]["id"]
        label = f"**Punkt wyboru {number}**" if lang == "pl" else f"**Choice {number}**"

        def head(name: str, label: str = label) -> str:
            name = _meaningful_title(name, unit_name)
            return f"{label} — {name}" if name else label

        omen = (events.get(eid) or {}).get("prevDesc") if chain[0]["type"] == "EVENT" and eid in events else None
        _chain_lines(out, renderer, lang, chain, action, events, head, omen=omen)


def _unit2nameid(static: StaticData) -> dict[int, int]:
    """unit id → ``nameID`` (id wpisu lokalizacji z nazwą)."""
    out: dict[int, int] = {}
    for folder in ("enemy", "abnormality-unit", "abnormality-part"):
        for path in static.files(folder):
            for row in _rows_file(static, f"{folder}/{path.name}"):
                nid = row.get("nameID")
                uid = row.get("id")
                if nid and uid:
                    out[int(uid)] = int(nid)
    return out


# ----------------------------------------------------------------- lokalizacja
def _panic_map(snapshot) -> dict[int, dict]:
    """id → wiersz PanicInfo (pl z fallbackiem en) ze wszystkich plików PanicInfo*."""
    out: dict[int, dict] = {}
    for lang in ("pl", "en"):
        for logical in sorted(snapshot.files.get(lang, {})):
            PureName = PurePosixPath(logical).name
            if not PureName.startswith("PanicInfo"):
                continue
            try:
                data = load_lenient(snapshot.read(lang, logical))
            except Exception:
                continue
            rows = data.get("dataList") if isinstance(data, dict) else data
            for r in rows or []:
                pid = r.get("id")
                if pid is None:
                    continue
                rec = {k: r.get(k) for k in ("panicName", "lowMoraleDescription", "panicDescription")}
                if not rec.get("panicName"):
                    continue
                cur = out.setdefault(int(pid), {})
                for k, v in rec.items():
                    if v and not cur.get(k):
                        cur[k] = v
    return out


def _loc_row(enemies_loc: dict[int, dict], unit2nameid: dict[int, int], uid: int) -> dict:
    row = enemies_loc.get(uid, {})
    nid = unit2nameid.get(uid)
    if nid and not (row.get("name") or row.get("desc")):
        row = enemies_loc.get(nid, row)
    return row


def _unit_name(enemies_loc: dict[int, dict], unit2nameid: dict[int, int], uid: int) -> str:
    row = _loc_row(enemies_loc, unit2nameid, uid)
    return one_line(to_markdown(row.get("name"))) or f"jednostka {uid}"


def _enemy_text_maps(texts: Texts) -> tuple[dict[int, dict], dict[int, list], dict[int, dict]]:
    """id → (name, desc) wrogów / id → levelList skilli / id → pasywki."""
    enemies: dict[int, dict] = {}
    for row in texts.family("Enemies"):
        try:
            enemies[int(row["id"])] = row
        except (KeyError, TypeError, ValueError):
            continue
    skills: dict[int, list] = {}
    for table in ("Skills_Enemy", "Skills_Abnormality", "Skills_Tutorial"):
        for row in texts.family(table):
            try:
                skills[int(row["id"])] = row.get("levelList", []) or []
            except (KeyError, TypeError, ValueError):
                continue
    passives: dict[int, dict] = {}
    for table in ("Passives_Enemy", "Passives_Abnormality"):
        for row in texts.family(table):
            try:
                passives[int(row["id"])] = row
            except (KeyError, TypeError, ValueError):
                continue
    return enemies, skills, passives


def _unit_keywords(texts: Texts) -> dict[str, str]:
    """``UnitKeyword_<KOD>`` → nazwa kodu w języku czytanki (E-117, E-136)."""
    out: dict[str, str] = {}
    for key, row in texts.by_id("UnitKeyword").items():
        name = one_line(to_markdown(row.get("content")))
        if name:
            out[key] = name
    return out


def unit_tags(row: dict, keywords: dict[str, str]) -> list[str]:
    """„Cechy” jednostki jak w grze: ``unitKeywordList`` + ``associationList`` (E-136).

    Nazwy z ``UnitKeyword_<KOD>`` (przynależność, frakcja, typ: „Zaułki”, „Palce”,
    „Sprzęt E.G.O”). Kody bez nazwy w plikach gry (``SMALL``, ``SALSOO``,
    ``REGULAR``, ``MERMAID``…) są techniczne i gra ich nie pokazuje — pomijane.
    Przynależność bez wpisu: ``X_CORP`` → „X Corp.” (forma Tłumacza, E-101).
    """
    names: list[str] = []
    for code in (row.get("unitKeywordList") or []) + (row.get("associationList") or []):
        name = keywords.get(f"UnitKeyword_{code}")
        if not name:
            match = re.fullmatch(r"([A-Z])_CORP", str(code))
            name = f"{match[1]} Corp." if match else ""
        if name and name not in names:
            names.append(name)
    return names


# etykieta zamiast treści: pole ``clue`` ma w grze samą nazwę pola („Clue”/„Poszlaka”)
CLUE_PLACEHOLDER = {"clue", "hint", "poszlaka", "wskazówka"}


def _ab_guides(texts: Texts) -> dict[int, dict]:
    """id jednostki → dziennik obserwacji Anomalii z ``AbnormalityGuides*`` (E-136).

    Wiersz przewodnika ma ``id`` jednostki, ``codeName`` (klasa i numer, np.
    ``F-04-03-04``), ``name``, ``clue`` (poszlaka) i ``storyList`` (wpisy
    odblokowywane po kolejnych walkach). Wiersze części Anomalii mają tylko
    ``desc`` (nazwa części) — nie są dziennikiem, więc ich nie zbieramy.
    """
    out: dict[int, dict] = {}
    for row in texts.family("AbnormalityGuides"):
        try:
            gid = int(row["id"])
        except (KeyError, TypeError, ValueError):
            continue
        stories: dict[int, str] = {}
        for entry in row.get("storyList") or []:
            story = entry.get("story")
            if story and story.strip():
                stories.setdefault(int(entry.get("level") or 0), story)
        clue = (row.get("clue") or "").strip()
        real_clue = bool(clue) and clue.lower() not in CLUE_PLACEHOLDER
        if not stories and not real_clue:
            continue
        rec = out.setdefault(gid, {"code": "", "name": "", "clue": "", "stories": {}})
        if row.get("codeName") and not rec["code"]:
            rec["code"] = str(row["codeName"])
        if row.get("name") and not rec["name"]:
            rec["name"] = row["name"]
        if real_clue and not rec["clue"]:
            rec["clue"] = clue
        for level, story in stories.items():
            rec["stories"].setdefault(level, story)
    return out


def threat_caption(row: dict, guide: dict | None) -> str:
    """Wiersz pod nazwą Anomalii: klasa zagrożenia · kod Kompendium (E-139).

    Format jak w kartach E.G.O („ZAYIN · Standard”): ``WAW · F-04-03-04``.
    Klasa z ``classType`` (dosłownie, także ``ZYAIN``), kod z ``codeName``
    wpisu ``AbnormalityGuides*`` — bez cyfr (``??-??-??-??``, ``-``) pomijany,
    tak samo jak w tytule dziennika (E-136). Bez klasy i kodu — pusty wiersz.
    """
    threat = str((row or {}).get("classType") or "").strip()
    code = str((guide or {}).get("code") or "").strip()
    if not any(char.isdigit() for char in code):
        code = ""
    return " · ".join(part for part in (threat, code) if part)


def _guide_title(rec: dict, renderer: "Renderer") -> str:
    """``codeName · nazwa`` dziennika; klasa nieznana w grze (``??-??-??-??``)
    i nazwa-zaślepka (``???``) pomijane — karta nad dziennikiem ma nazwę (E-136)."""
    code = str(rec.get("code") or "")
    if not any(char.isdigit() for char in code):
        code = ""
    name = one_line(renderer.kw(rec.get("name")))
    if not name.strip("? "):
        name = ""
    return " · ".join(part for part in (code, name) if part)


def _render_guide(out: list[str], renderer: "Renderer", lang: str, heading: str, rec: dict) -> None:
    """Dziennik obserwacji Anomalii pod jej kartą: kod i nazwa, wpisy po kolei, poszlaka."""
    if not rec or not (rec.get("stories") or rec.get("clue")):
        return
    label = "Dziennik obserwacji" if lang == "pl" else "Observation diary"
    out += [f"{heading} {label}", ""]
    title = _guide_title(rec, renderer)
    if title:
        out += [f"*{title}*", ""]
    entry = "Wpis" if lang == "pl" else "Entry"
    for index, level in enumerate(sorted(rec.get("stories") or {}), 1):
        story = _diary(_clean(renderer.kw((rec["stories"] or {})[level])))
        if story:
            out += [f"**{entry} {index}**", "", story, ""]
    clue = one_line(renderer.kw(rec.get("clue")))
    if clue:
        out += [f"*{'Poszlaka' if lang == 'pl' else 'Clue'}:* {clue}", ""]


# ----------------------------------------------------------------- renderery
class Renderer:
    """Etykiety grzechów/ataków z Localize + renderery statystyk."""

    def __init__(self, texts: Texts, lang: str) -> None:
        self.texts = texts
        self.lang = lang
        self.sins = {k: one_line(to_markdown(v.get("name"))) for k, v in texts.by_id("AttributeText").items()}
        ui = {k: one_line(to_markdown(v.get("content"))) for k, v in texts.by_id("BattleUIText").items()}
        self.resist_names = {k: one_line(to_markdown(v.get("content"))) for k, v in texts.by_id("ResistText").items()}
        self.attacks = {code: ui.get(key) or code.title() for code, key in
                        (("SLASH", "slash"), ("PENETRATE", "penetrate"), ("HIT", "hit"))}

    def sin(self, key: object) -> str:
        return self.sins.get(str(key), str(key).title() if key else "—")

    def attack(self, key: object) -> str:
        return self.attacks.get(str(key), str(key).title() if key else "—")

    def kw(self, text: object) -> str:
        return to_markdown(text, self.texts.keywords)

    def resists(self, resist_info: dict) -> str:
        parts = []
        for entry in (resist_info or {}).get("atkResistList", []):
            value = entry.get("value")
            if value != 1:
                parts.append(f"{self.attack(entry.get('type'))} ×{number(value)}")
        for entry in (resist_info or {}).get("attributeResistList", []):
            value = entry.get("value")
            if value != 1:
                label = self.sin(entry.get("type"))
                key, fallback = RESIST_NOTES.get(float(value), ("", ""))
                note = self.resist_names.get(key) or fallback
                parts.append(f"{label} ×{number(value)}" + (f" ({note})" if note else ""))
        return "; ".join(parts) or f"wszystkie ×1 ({self.resist_names.get('resist_normal') or 'Normal'})"

    def stats_table(self, row: dict, panic_name: str | None = None,
                    tags: list[str] | None = None) -> list[str]:
        hp = row.get("hp", {}) or {}
        out = ["| Parametr | Wartość |", "|---|---|"]
        if tags is not None:
            # „Cechy” jak w grze (E-136): tagi jednostki, pierwszy wiersz tabeli
            out.append(f"| Cechy | {', '.join(tags) or '—'} |")
        out.append(f"| Poziom | {number(row.get('level', '—'))} |")
        out.append(f"| HP | {number(hp.get('defaultStat', '—'))} (+{number(hp.get('incrementByLevel', '—'))} za poziom) |")
        speeds = " / ".join(f"{a}–{b}" for a, b in zip(row.get("minSpeedList", []) or [],
                                                       row.get("maxSpeedList", []) or []))
        if speeds:
            out.append(f"| Szybkość | {speeds} |")
        starts = row.get("startActionSlotNumList") or row.get("startActionSlotNum")
        if starts:
            if isinstance(starts, list):
                out.append(f"| Sloty akcji | start: {'/'.join(str(s) for s in starts)}"
                           f" · maks. {number(row.get('maxActionSlotNum', '—'))} |")
            else:
                out.append(f"| Sloty akcji | start: {number(starts)}"
                           f" · maks. {number(row.get('maxActionSlotNum', '—'))} |")
        stagger = " / ".join(f"{v}%" for v in (row.get("breakSection", {}) or {}).get("sectionList", []))
        if stagger:
            out.append(f"| Progi przełamania | {stagger} |")
        out += self._sp_rows(row, panic_name)
        out.append(f"| Odporności | {self.resists(row.get('resistInfo', {}) or {})} |")
        return out

    def _sp_rows(self, row: dict, panic_name: str | None = None) -> list[str]:
        """Wiersze poczytalności (progi) i typu paniki; (0,0) = brak mechaniki SP."""
        low, pan = row.get("lowMorale"), row.get("panic")
        out: list[str] = []
        if low is not None and (low != 0 or (pan or 0) != 0):
            bits = [f"Niskie Morale przy SP {number(low)}"]
            if pan is not None and pan != 0:
                bits.append(f"Panika przy SP {number(pan)}")
            out.append("| Poczytalność | " + " · ".join(bits) + " |")
        ptype = row.get("panicType")
        if ptype:
            out.append(f"| Typ paniki | {panic_name or '(brak danych)'} |")
        return out

    def sp_effects(self, row: dict, panic_rec: dict | None) -> list[str]:
        """Efekt Niskiego Morale / Efekt Paniki wg PanicInfo; tylko gdy dane istnieją."""
        low, pan = row.get("lowMorale"), row.get("panic")
        out: list[str] = []
        if low is not None and (low != 0 or (pan or 0) != 0):
            low_d = panic_rec.get("lowMoraleDescription") if panic_rec else None
            if low_d:
                out.append(f"**Efekt Niskiego Morale:** {self.kw(low_d)}")
            pan_d = panic_rec.get("panicDescription") if panic_rec else None
            if pan_d:
                out.append(f"**Efekt Paniki:** {self.kw(pan_d)}")
            out.append("")
        return out


def _wave_line(enemies_loc: dict[int, dict], unit2nameid: dict[int, int], wave: dict,
               name_of=None) -> str:
    units = []
    for bucket, tag in (("unitList", ""), ("subUnitList", " (wsparcie)")):
        for unit in wave.get(bucket, []) or []:
            uid = int(unit.get("unitID", 0) or 0)
            name = name_of(uid) if name_of else _unit_name(enemies_loc, unit2nameid, uid)
            count = unit.get("unitCount", 1)
            level = unit.get("unitLevel")
            units.append(f"{name} ×{count}" + (f" (poz. {level})" if level is not None else "") + tag)
    return "; ".join(units) or "—"


def _skill_static(static: StaticData) -> dict[int, dict]:
    return {row["id"]: row for row in static.rows("skill") if "id" in row}


def _render_skills(out: list[str], renderer: Renderer, ids_numbers: list[dict],
                   skills_loc: dict[int, list], skills_static: dict[int, dict],
                   heading: str = "#####") -> None:
    shown = 0
    for entry in ids_numbers:
        sid = entry.get("skillId")
        if sid is None or int(sid) <= 0:
            continue
        number_of = entry.get("number", 1)
        levels = skills_loc.get(int(sid), []) or []
        name = one_line(to_markdown(levels[-1].get("name"))) if levels else "(bez nazwy)"
        count_note = f" (×{number_of})" if number_of and number_of != 1 else ""
        out += [f"{heading} Umiejętność: {name}{count_note}", ""]
        data = skills_static.get(int(sid), {})
        entries = data.get("skillData", []) or []
        rows = merged_levels(entries, "gaksungLevel") if any("gaksungLevel" in e for e in entries) else \
            [(1, entries[0])] if entries else []
        if rows:
            out += ["| Poz. | Grzech | Typ | Moc bazowa | Moc monety | Monety | Cele |",
                    "|---:|---|---|---:|---:|---:|---:|"]
            for level, state in rows:
                kind = DEFENSE.get(state.get("defType")) if state.get("defType") != "ATTACK" else None
                cells = (renderer.sin(state.get("attributeType")),
                         kind or renderer.attack(state.get("atkType")),
                         number(state.get("defaultValue", "—")),
                         coin_text(state.get("coinList", [])),
                         str(len(state.get("coinList", []) or [])),
                         str(state.get("targetNum", "—")))
                out.append(f"| {level} | " + " | ".join(cells) + " |")
            out.append("")
        shown += 1
    if not shown:
        out += [f"{heading} Umiejętności", "", "*Brak danych o umiejętnościach.*", ""]


# robocze notatki KR w danych gry przy pasywkach, których gra nie pokazuje:
# „나오면 안되는 텍스트 (번역 x)” (tekst, który nie powinien się pojawić — nie
# tłumaczyć), „(미사용 패시브)” (nieużywana pasywka) — pomijane (E-101)
DEV_NOTE = re.compile(r"나오면 안되는|미사용|번역 x")


def _render_passives(out: list[str], renderer: Renderer, passive_ids: list,
                     passives_loc: dict[int, dict]) -> None:
    lines = []
    hidden = 0
    for pid in passive_ids or []:
        row = passives_loc.get(int(pid))
        if not row:
            continue
        if DEV_NOTE.search(f"{row.get('name') or ''} {row.get('desc') or ''}"):
            hidden += 1
            continue
        name = one_line(to_markdown(row.get("name")))
        desc = renderer.kw(row.get("desc"))
        lines.append(f"- **{name or pid}** — {desc}" if desc else f"- **{name or pid}**")
    if lines:
        out += ["**Pasywki:**", ""]
        out += lines
        out.append("")
    elif passive_ids and len(passive_ids) > hidden:
        out += ["**Pasywki:** *(przypisane pasywki bez danych lokalizacji)*", ""]


OCC_MARK = "\x00OCC:{}\x00"
OCC_MARK_RE = re.compile("\x00OCC:(\\d+)\x00")


class Context:
    """Wspólne mapy dla całej serii."""

    def __init__(self, texts: Texts, lang: str) -> None:
        self.texts = texts
        self.lang = lang
        self.static = StaticData(ROOT / "index" / "static-data")
        self.renderer = Renderer(texts, lang)
        self.enemies_loc, self.skills_loc, self.passives_loc = _enemy_text_maps(texts)
        self.keywords = _unit_keywords(texts)
        self.guides = _ab_guides(texts)
        self.skills_static = _skill_static(self.static)
        self.unit2nameid = _unit2nameid(self.static)
        self.uid2static = _uid2static(self.static)
        self.unit_events = _unit_events(self.static, self.uid2static)
        self.events_loc, self.event_logs = _ab_event_maps(texts)
        self.action_loc = _action_event_map(texts)
        self.choice_events = _choice_events(self.static)
        self.panic_map = _panic_map(texts.snapshot)
        self.stage_fam = _stage_fam_map(texts)
        dungeon_ab = _dungeon_ab_ids(self.static)
        self.waves = _all_waves(self.static, self.stage_fam, dungeon_ab)
        self.pools = _ab_pools(self.static, dungeon_ab)
        # lochy: w etapie-gospodarzu albo jako osobny blok części
        self.loose_dungeons: dict[str, list[dict]] = {}
        for dungeon in _dungeons(self.static, texts, self.stage_fam):
            if dungeon["host"] is not None:
                rec = self.waves.setdefault(dungeon["host"], {"waves": [], "fam": dungeon["fam"],
                                                              "dungeons": []})
                rec["dungeons"].append(dungeon)
            else:
                self.loose_dungeons.setdefault(dungeon["fam"], []).append(dungeon)
        self.families = _families(self.static)
        for rec in self.waves.values():
            self.families.setdefault(rec["fam"], {}).setdefault("waves", True)
        for fam in self.loose_dungeons:
            self.families.setdefault(fam, {}).setdefault("waves", True)
        for recs in self.pools.values():
            for rec in recs:
                self.families.setdefault(rec["fam"], {}).setdefault("waves", True)
        # stan pliku (części): karty tylko przy pierwszym wystąpieniu (E-105)
        self.begin_file()
        self.card_count = 0
        self.used_uids: set[int] = set()
        all_waves = [w for rec in self.waves.values() for w in _block_waves(rec)]
        all_waves += [w for recs in self.loose_dungeons.values()
                      for d in recs for w in _dungeon_waves(d)]
        all_waves += [w for recs in self.pools.values()
                      for rec in recs for w in rec["waves"]]
        for wave in all_waves:
            for bucket in ("unitList", "subUnitList"):
                for unit in wave.get(bucket) or []:
                    uid = int(unit.get("unitID", 0) or 0)
                    if uid:
                        self.used_uids.add(uid)
        self.unit2fam: dict[int, str] = {}
        for fam, flags in self.families.items():
            for rel, kind in self._fam_tables(fam):
                for row in self._rows(rel):
                    self.unit2fam.setdefault(int(row["id"]), fam)

    def _fam_tables(self, fam: str) -> list[tuple[str, str]]:
        if fam == "common":
            return [("enemy/enemy.json", "enemy"), ("abnormality-unit/abnormality-unit.json", "unit")]
        out = [(f"enemy/enemy-{fam}.json", "enemy"),
               (f"abnormality-unit/abnormality-unit-{fam}.json", "unit")]
        return out

    def _rows(self, rel: str) -> list[dict]:
        return [r for r in _rows_file(self.static, rel) if r.get("id") is not None]

    def name(self, uid: int) -> str:
        return _unit_name(self.enemies_loc, self.unit2nameid, uid)

    def begin_file(self) -> None:
        """Nowy plik (Canto/część): karty znów przy pierwszym wystąpieniu."""
        self.seen = set()
        self.file_occ = {}
        self.canon: dict[int, int] = {}       # uid → uid karty, która go opisuje
        self.label: dict[int, str] = {}       # uid karty → nazwa (z „wariant N”)
        self.card_keys: dict[str, int] = {}   # treść karty → uid karty
        self.name_variants: dict[str, int] = {}
        self.encounter_no = 0

    def encounter(self, out: list[str], waves: list[dict], heading: str = "####") -> int:
        """Pod falami spotkania: pełne karty jednostek, które w tym pliku
        pojawiają się po raz pierwszy; pozostałe — odsyłacz (E-105).

        Jednostka o tej samej nazwie i identycznej karcie co już opisana (inne
        id w danych gry) liczy się jako ta sama; ta sama nazwa z innymi danymi
        (statystyki, umiejętności) dostaje własną kartę „(wariant N)”.
        → liczba kart."""
        self.encounter_no += 1
        old: list[int] = []
        new: set[int] = set()
        cards: list[list[str]] = []
        for uid, rec in _occurrences(self, waves).items():
            if uid not in self.canon:
                tmp: list[str] = []
                self.card(tmp, uid, None, heading)
                key = "\n".join(tmp[1:]).replace(OCC_MARK.format(uid), "")
                if key in self.card_keys:
                    self.card_count -= 1
                    self.canon[uid] = self.card_keys[key]
                else:
                    self.card_keys[key] = self.canon[uid] = uid
                    name = self.name(uid)
                    n = self.name_variants[name] = self.name_variants.get(name, 0) + 1
                    self.label[uid] = name if n == 1 else f"{name} (wariant {n})"
                    tmp[0] = f"{heading} {self.label[uid]}"
                    cards.append(tmp)
                    new.add(uid)
                    self.seen.add(uid)
            cid = self.canon[uid]
            self._add_occ(cid, rec)
            if cid not in new and cid not in old:
                old.append(cid)
        for wi, wave in enumerate(waves, 1):
            out.append(f"- **Fala {wi}:** {_wave_line(self.enemies_loc, self.unit2nameid, wave, self.wave_name)}")
        if waves:
            out.append("")
        if old:
            out += ["*Opis przy wcześniejszym spotkaniu: "
                    + ", ".join(dict.fromkeys(self.label[cid] for cid in old)) + ".*", ""]
        for tmp in cards:
            out += tmp
        return len(cards)

    def wave_name(self, uid: int) -> str:
        """Nazwa w linii fali — z „(wariant N)”, gdy ta sama nazwa ma kilka kart."""
        return self.label.get(self.canon.get(uid, uid)) or self.name(uid)

    def _add_occ(self, cid: int, rec: dict) -> None:
        agg = self.file_occ.setdefault(cid, {"count": 0, "levels": set(), "support": False,
                                             "encounters": set()})
        agg["count"] += rec["count"]
        agg["levels"] |= rec["levels"]
        agg["support"] = agg["support"] or rec["support"]
        agg["encounters"].add(self.encounter_no)

    def occ_line(self, uid: int) -> str:
        """Wystąpienia jednostki w całym pliku (wstawiane po zbudowaniu pliku)."""
        rec = self.file_occ.get(uid) or {"count": 0, "levels": set(), "support": False, "encounters": set()}
        levels = sorted(rec["levels"])
        lvl_note = "poz. " + ", ".join(str(x) for x in levels) if levels else "poz. —"
        n = len(rec["encounters"])
        where = "w 1 spotkaniu" if n == 1 else f"w {n} spotkaniach"
        tags = " · też jako wsparcie" if rec["support"] else ""
        return f"*Wystąpienia w tej części: ×{rec['count']} {where} ({lvl_note}){tags}.*"

    def resolve_occ(self, text: str) -> str:
        return OCC_MARK_RE.sub(lambda m: self.occ_line(int(m.group(1))), text)

    def card(self, out: list[str], uid: int, occ: dict | None, heading: str = "####") -> None:
        """Karta jednostki: wystąpienia, statystyki, opis, umiejętności, pasywki.

        ``occ=None`` — wystąpienia w całym pliku (znacznik rozwiązywany przez
        ``resolve_occ`` po zbudowaniu pliku)."""
        self.card_count += 1
        kind, row = self.uid2static.get(uid, ("", {}))
        name = self.name(uid)
        out += [f"{heading} {name}", ""]
        if kind == "anomalia":
            caption = threat_caption(row, self.guides.get(uid))
            if caption:
                out += [caption, ""]
        if occ is None:
            out += [OCC_MARK.format(uid), ""]
        else:
            levels = sorted(occ["levels"])
            tags = " · też jako wsparcie" if occ.get("support") else ""
            lvl_note = "poz. " + ", ".join(str(x) for x in levels) if levels else "poz. —"
            out += [f"*Wystąpienia: ×{occ['count']} ({lvl_note}){tags}.*", ""]
        if not row:
            out += ["*Brak danych statystyk w StaticData.*", ""]
            return
        panic_rec = self.panic_map.get(row.get("panicType")) or None
        out += self.renderer.stats_table(row, (panic_rec or {}).get("panicName"),
                                         unit_tags(row, self.keywords))
        out.append("")
        out += self.renderer.sp_effects(row, panic_rec)
        desc = self.renderer.kw(_loc_row(self.enemies_loc, self.unit2nameid, uid).get("desc"))
        if desc:
            out += [f"*Opis:* {desc}", ""]
        # dziennik obserwacji Anomalii (E-136): fabularne wpisy o tej jednostce
        _render_guide(out, self.renderer, self.lang, f"{heading}#", self.guides.get(uid) or {})
        _render_events(out, self.renderer, self.unit_events.get(uid, []), self.events_loc,
                       self.event_logs, self.lang, f"{heading}#", name, self.action_loc, self.choice_events)
        raw_parts = row.get("abnormalityPartList", []) or []
        part_ids = [int(p if isinstance(p, (int, float)) else p.get("id", 0) or 0) for p in raw_parts]
        if part_ids:
            out += ["**Części (anatomia):**", ""]
            for pid in part_ids:
                _, prow = self.uid2static.get(pid, ("część", {}))
                ploc = _loc_row(self.enemies_loc, self.unit2nameid, pid)
                pname = one_line(to_markdown(ploc.get("name"))) or "(bez nazwy)"
                out += [f"{heading}# {pname}", ""]
                if prow:
                    # części to anatomia, nie osobne jednostki — gra nie pokazuje im „Cech”
                    p_panic = self.panic_map.get(prow.get("panicType")) or None
                    out += self.renderer.stats_table(prow, (p_panic or {}).get("panicName"))
                    out.append("")
                    out += self.renderer.sp_effects(prow, p_panic)
                pdesc = self.renderer.kw(ploc.get("desc"))
                if pdesc:
                    out += [f"*Opis:* {pdesc}", ""]
        _render_skills(out, self.renderer, row.get("attributeList", []) or [],
                       self.skills_loc, self.skills_static, heading=f"{heading}#")
        _render_passives(out, self.renderer, (row.get("passiveSet", {}) or {}).get("passiveIdList"),
                         self.passives_loc)


def _occurrences(ctx: Context, waves: list[dict]) -> dict[int, dict]:
    """uid → {count, levels, support} w kolejności pierwszego wystąpienia."""
    out: dict[int, dict] = {}

    def add(uid: int, count: int, level, support: bool) -> None:
        if uid <= 0:
            return
        rec = out.setdefault(uid, {"count": 0, "levels": set(), "support": False})
        rec["count"] += count
        if level is not None:
            rec["levels"].add(int(level))
        rec["support"] = rec["support"] or support

    for wave in waves:
        for unit in wave.get("unitList") or []:
            add(int(unit.get("unitID", 0) or 0), int(unit.get("unitCount", 1) or 1),
                unit.get("unitLevel"), False)
        for unit in wave.get("subUnitList") or []:
            add(int(unit.get("unitID", 0) or 0), int(unit.get("unitCount", 1) or 1),
                unit.get("unitLevel"), True)
    return out


def _stage_block(ctx: Context, out: list[str], sid: int) -> None:
    rec = ctx.waves[sid]
    stage_row = next((r for r in _stage_rows(ctx.texts, rec["fam"])
                      if int(r.get("id", 0) or 0) == sid), None)
    label = stage_label(sid)
    heading = f"### Etap {label or sid}"
    if stage_row:
        title = one_line(to_markdown(stage_row.get("title")))
        if title:
            heading += f" · {title}"
    out += [heading, ""]
    if rec["waves"]:
        ctx.encounter(out, rec["waves"])
    for dungeon in rec.get("dungeons") or []:
        _dungeon_lines(ctx, out, dungeon)


def _dungeon_waves(dungeon: dict) -> list[dict]:
    """Fale walk lochu: węzły mapy i walki uruchamiane przez wydarzenia."""
    waves = [w for battle in dungeon["battles"] for w in battle["waves"]]
    for bid_waves in (dungeon.get("event_battles") or {}).values():
        waves += bid_waves
    return waves


def _block_waves(rec: dict) -> list[dict]:
    """Fale etapu razem z falami wszystkich walk jego lochów."""
    waves = list(rec["waves"])
    for dungeon in rec.get("dungeons") or []:
        waves += _dungeon_waves(dungeon)
    return waves


DUNGEON_INTRO = ("Walki i wydarzenia lochu wg mapy gry: piętra i sektory po"
                 " kolei. „Ścieżka i z n” = sektor z kilkoma węzłami do wyboru"
                 " (gracz wybiera jeden). Wydarzenia — sama narracja z wyborami;"
                 " walki, które mogą z nich wyniknąć, z falami. Pod każdą walką"
                 " karty przeciwników, którzy pojawiają się w tej części po raz"
                 " pierwszy.")


def _place(step: dict) -> str:
    where = f"sektor {step['sector']}"
    if step["floors"] > 1:
        where = f"piętro {step['floor']}, {where}"
    vi, vn = step["variant"]
    if vn > 1:
        where += f"; ścieżka {vi} z {vn}"
    return where


def _waves_lines(ctx: Context, out: list[str], waves: list[dict]) -> None:
    """Fale spotkania, a pod nimi karty nowych przeciwników (E-105)."""
    if hasattr(ctx, "encounter"):
        ctx.encounter(out, waves)
        return
    for wi, wave in enumerate(waves, 1):
        out += [f"- **Fala {wi}:** {_wave_line(ctx.enemies_loc, ctx.unit2nameid, wave)}"]
    out.append("")


def _dungeon_lines(ctx: Context, out: list[str], dungeon: dict) -> None:
    """Walki (zwykłe, trudne, z Anomaliami, bossowie) i wydarzenia lochu."""
    title = (f"**{dungeon['name']} — walki i wydarzenia**" if dungeon["name"]
             else "**Loch — walki i wydarzenia**")
    out += [title, "", f"*{DUNGEON_INTRO}*", ""]
    number = 0
    for step in dungeon.get("steps") or dungeon["battles"]:
        if step.get("kind") == "event":
            _dungeon_event_lines(ctx, out, step, dungeon.get("event_battles") or {})
            continue
        number += 1
        line = f"**Spotkanie {number} · {step['label']}** ({_place(step)})"
        if step["title"]:
            line += f" — *{step['title']}*"
        out += [line, ""]
        _waves_lines(ctx, out, step["waves"])


def _dungeon_event_lines(ctx: Context, out: list[str], step: dict,
                         battles: dict[int, list]) -> None:
    """Wydarzenie węzła lochu i jego ciągi dalsze (E-100) — patrz ``_chain_lines``."""
    def head(name: str) -> str:
        line = (f"**Wydarzenie · {name}**" if name else "**Wydarzenie**") + f" ({_place(step)})"
        return line + (f" — *{step['title']}*" if step["title"] else "")

    _chain_lines(out, ctx.renderer, ctx.lang, step["chain"], ctx.action_loc, ctx.events_loc, head,
                 battles, lambda o, waves: _waves_lines(ctx, o, waves))


def _loose_dungeon_block(ctx: Context, out: list[str], dungeon: dict) -> int:
    """Loch bez etapu-gospodarza (wydarzenia) → liczba kart."""
    out += [f"### {dungeon['name'] or 'Loch ' + str(dungeon['id'])}", ""]
    _dungeon_lines(ctx, out, dungeon)
    return len(_occurrences(ctx, _dungeon_waves(dungeon)))


def _fam_section(ctx: Context, out: list[str], fam: str) -> tuple[int, int]:
    """Blok jednej rodziny: etapy + pula bez przypisania. → (etapy, karty)."""
    stage_rows = _stage_rows(ctx.texts, fam)
    stage_ids = [int(r.get("id", 0) or 0) for r in stage_rows]
    wave_ids = [sid for sid in stage_ids if sid in ctx.waves]
    wave_ids += sorted(sid for sid, rec in ctx.waves.items()
                       if rec["fam"] == fam and sid not in wave_ids)
    cards = 0
    pool = [int(row["id"]) for rel, _ in ctx._fam_tables(fam)
            for row in ctx._rows(rel) if int(row["id"]) not in ctx.used_uids]
    loose = ctx.loose_dungeons.get(fam, [])
    if not wave_ids and not pool and not loose:
        return 0, 0
    out += [f"## Część: {_fam_label(fam)}", ""]
    for sid in sorted(wave_ids):
        _stage_block(ctx, out, sid)
    for dungeon in loose:
        _loose_dungeon_block(ctx, out, dungeon)
    # pula części: jednostki tej rodziny, które nie występują w żadnym etapie
    if pool:
        out += [f"## Pula {_fam_label(fam)} — jednostki bez przypisanego etapu", ""]
        for uid in sorted(pool):
            ctx.card(out, uid, {"count": 0, "levels": set(), "support": False})
    return len(wave_ids) + len(loose), cards


INTRO = ("Chronologicznie: każde spotkanie (etap, walka lochu, walka po"
         " wydarzeniu) — fale przeciwników, a pod nimi pełne karty"
         " (statystyki, opis, umiejętności z mocami monet, pasywki; Anomalie z"
         " częściami i punktami wyboru) tylko tych jednostek, które w tej"
         " części pojawiają się po raz pierwszy; przy kolejnych spotkaniach —"
         " odsyłacz. „poz.” = poziom jednostki; „(wsparcie)” = jednostka"
         " towarzysząca; „×N” = liczba sztuk. Wartości bazowe z StaticData."
         " Karty podają też „Cechy” jednostki (tagi jak w grze: przynależność,"
         " frakcja, typ) oraz pod kartą Anomalii jej Dziennik obserwacji"
         " (fabularne wpisy odblokowywane po kolejnych walkach, z poszlaką)."
         " Etapy-lochy:"
         " wszystkie walki z mapy lochu (zwykłe, trudne, z Anomaliami,"
         " bossowie) wg pięter i sektorów. Walki z Anomaliami spoza map lochów"
         " → sekcja „Spotkania z Anomalią”.")

POOL_INTRO = ("Walki z Anomaliami tego rozdziału wg danych gry — numer to"
              " porządek spotkania; dane nie wskazują, przy której misji lub"
              " na którym piętrze lochu każde występuje.")


def _pool_section(ctx: Context, out: list[str], chapter: int,
                  records: list[dict]) -> tuple[int, int]:
    """Sekcja spotkań z Anomaliami rozdziału → (spotkania, karty)."""
    if not records:
        return 0, 0
    label = f"Canto {ROMAN.get(chapter, chapter)}"
    out += [f"## Spotkania z Anomalią — {label}", "", POOL_INTRO, ""]
    encounters = cards = 0
    for rec in records:
        out += [f"### Spotkanie {rec['ord']}", ""]
        cards += ctx.encounter(out, rec["waves"])
        encounters += 1
    return encounters, cards


def _slug_numbered(n: int, slug: str) -> str:
    """``01_prolog_PL.md`` z licznikiem porządkowym zamiast wbudowanego numeru."""
    return f"{n:02d}_{slug.split('_', 1)[1]}"


def build_deployments_series(texts: Texts, lang: str, out_dir: Path) -> list[dict]:
    """Buduje serię deploymentów i zapisuje ją do ``out_dir`` (bez spisu)."""
    ctx = Context(texts, lang)
    grouped = {fam for _, _, fams in GROUPS for fam in fams}
    misc_fams = [fam for fam, flags in ctx.families.items()
                 if fam != "common" and fam not in grouped]
    summary: list[dict] = []
    ordinal = 0

    def write_file(body_slug: str, title: str, out: list[str],
                   stages: int, cards: int) -> None:
        nonlocal ordinal
        ordinal += 1
        out_dir.mkdir(parents=True, exist_ok=True)
        name = _slug_numbered(ordinal, body_slug)
        cards = ctx.card_count
        text = ctx.resolve_occ("\n".join(out).rstrip() + "\n")
        (out_dir / name).write_text(align_markdown_tables(text), encoding="utf-8")
        summary.append({"name": name, "title": title, "stages": stages, "cards": cards})

    for slug, title, fams in GROUPS:
        out = [f"# {GAME} — {title} — deploymenty misji", "", INTRO, ""]
        ctx.begin_file()
        ctx.card_count = 0
        stages = cards = 0
        any_content = False
        for fam in fams:
            if fam not in ctx.families and not any(
                    rec["fam"] == fam for rec in ctx.waves.values()):
                continue
            s, c = _fam_section(ctx, out, fam)
            stages += s
            cards += c
            any_content = any_content or bool(s or c)
        for chapter, pool_fam in CHAPTER_FAM.items():
            if pool_fam in fams:
                e, c = _pool_section(ctx, out, chapter, ctx.pools.get(chapter, []))
                stages += e
                cards += c
                any_content = any_content or bool(e or c)
        if not any_content:
            continue
        write_file(slug, title, out, stages, cards)
    if misc_fams:
        out = [f"# {GAME} — {MISC_TITLE} — deploymenty misji", "", INTRO, ""]
        ctx.begin_file()
        ctx.card_count = 0
        stages = cards = 0
        for fam in misc_fams:
            s, c = _fam_section(ctx, out, fam)
            stages += s
            cards += c
        write_file(MISC_SLUG, MISC_TITLE, out, stages, cards)
    # zestaw wspólny: jednostki `enemy.json` bez przypisanego etapu
    pool = [int(row["id"]) for row in ctx._rows("enemy/enemy.json")
            if int(row["id"]) not in ctx.used_uids]
    if pool:
        out = [f"# {GAME} — {COMMON_TITLE}", "", INTRO, ""]
        ctx.begin_file()
        ctx.card_count = 0
        out += ["## Pula: zestaw wspólny (`enemy.json`)", ""]
        for uid in sorted(pool):
            ctx.card(out, uid, {"count": 0, "levels": set(), "support": False})
        write_file(COMMON_SLUG, COMMON_TITLE, out, 0, len(pool))
    return summary


def build_deployments_index(summary: list[dict], lang: str) -> str:
    suffix = lang.upper()
    out = [f"# {GAME} — Deploymenty misji — spis serii", "",
           "Chronologicznie: każde spotkanie z falami przeciwników, pod nim"
           " pełne karty jednostek (statystyki, opis, umiejętności, pasywki)"
           " przy ich pierwszym wystąpieniu w danej części; wydarzenia w"
           " miejscu, w którym występują. Kolejność jak seria fabuły.", "",
           f"| Plik | Część | Etapy | Karty jednostek |", "|---|---|---:|---:|"]
    for rec in summary:
        out.append(f"| `{rec['name']}` | {rec['title']} | {rec['stages']} | {rec['cards']} |")
    out.append("")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    import argparse

    from tools.md_table_align import align_markdown_tables

    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("snapshot", type=Path, nargs="?", default=ROOT / "build" / "czytanki" / "snapshot",
                        help="Localize snapshot: katalog z <lang>/ (domyślnie build/czytanki/snapshot z tools/build_czytanki.py)")
    parser.add_argument("--lang", default="pl")
    parser.add_argument("--out", type=Path, help="default: czytanki/deployment_<LANG>")
    args = parser.parse_args(argv)
    args.out = args.out or ROOT / "czytanki" / f"deployment_{args.lang.upper()}"
    args.out.mkdir(parents=True, exist_ok=True)
    suffix = args.lang.upper()
    with Snapshot.open(args.snapshot) as snapshot:
        summary = build_deployments_series(Texts(snapshot, args.lang), args.lang, args.out)
        (args.out / f"00_spis_DEPLOYMENT_{suffix}.md").write_text(
            align_markdown_tables(build_deployments_index(summary, args.lang)), encoding="utf-8")
    print(f"zapisano {len(summary) + 1} plików do {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
