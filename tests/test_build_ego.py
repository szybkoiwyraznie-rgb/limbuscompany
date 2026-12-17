"""Tests for tools/build_ego.py (the "plik E.G.O" Czytanka series).

Uses an invented Localize snapshot in the game's layout and an invented
``StaticData`` tree; every string is made up (``Synthetic …``) so no game text
leaks into the test suite. The cases pin the three defects found in E-126:

* the passive sections were never emitted (``Passive_Ego`` is keyed by the
  7-digit passive id, not by the 5-digit card id),
* the ``…12`` skill of a card that swaps its Awakening (``additionalList``)
  is a second combat skill, not a "variant",
* the ``…12`` skill of a story-only card (``Egos-a1c9p3``) is a staged version
  of the Awakening and belongs under the base card, whose id it repeats.
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.build_ego import Library
from tools.lcb_text import Texts
from tools.localize import Snapshot
from tools.static_data import StaticData


def _doc(rows: list[dict]) -> bytes:
    return json.dumps({"dataList": rows}, ensure_ascii=False).encode("utf-8")


def _static(rows: dict[str, list[dict]]) -> bytes:
    return json.dumps({"list": rows}, ensure_ascii=False).encode("utf-8")


def _localize() -> dict[str, bytes]:
    files: dict[str, bytes] = {
        "Egos.json": _doc([
            {"id": 20101, "name": "Synthetic base card", "desc": "Synthetic basic gear"},
            {"id": 20102, "name": "Synthetic swapped card", "desc": "Synthetic exclusive gear"},
            # newer than the StaticData mirror: no ``ego`` row, no skills (E-130 fallback)
            {"id": 20103, "name": "Synthetic unknown card", "desc": "Synthetic future gear"},
        ]),
        "Egos-a1c9p3.json": _doc([
            {"id": 201011, "name": "Synthetic staged card", "desc": "Synthetic staged gear"},
        ]),
        "Skills_Ego.json": _doc([
            # abName karty podstawowej = imię Grzesznika → bez tagu (E-131)
            {"id": 2010111, "levelList": [{"level": 1, "name": "Synthetic awaken", "desc": "",
                                            "abName": "Synthetic Sinner",
                                            "coinlist": [{"coindescs": [{"desc": "Synthetic coin awake"}]}]}]},
            {"id": 2010112, "levelList": [{"level": 1, "name": "Synthetic staged", "desc": "",
                                            "coinlist": [{"coindescs": [{"desc": "Synthetic coin staged"}]}]}]},
            {"id": 2010211, "levelList": [{"level": 1, "name": "Synthetic swapped awaken", "desc": "",
                                            "abName": "Synthetic Teddy",
                                            "coinlist": [{"coindescs": [{"desc": "Synthetic coin base"}]}]}]},
            {"id": 2010212, "levelList": [{"level": 1, "name": "Synthetic swapped skill", "desc": "",
                                            "coinlist": [{"coindescs": [{"desc": "Synthetic coin swapped"}]}]}]},
            {"id": 2010221, "levelList": [{"level": 1, "name": "Synthetic erosion", "desc": "",
                                            "coinlist": [{"coindescs": [{"desc": "Synthetic coin erosion"}]}]}]},
        ]),
        "Passive_Ego.json": _doc([
            {"id": 2010111, "name": "Synthetic passive", "desc": "Synthetic passive text",
             "flavor": "Synthetic flavor line"},
            {"id": 2010211, "name": "Synthetic passive two", "desc": "Synthetic passive two text"},
            {"id": 2010212, "name": "Synthetic passive two", "desc": "Synthetic passive two extended",
             "summary": "Synthetic summary"},
        ]),
        "Characters.json": _doc([{"id": 1, "name": "Synthetic Sinner"}]),
        "AttributeText.json": _doc([{"id": "CRIMSON", "name": "Synthetic sin"}]),
        "BattleUIText.json": _doc([{"id": "SLASH", "content": "Synthetic attack type"}]),
        "EGOVoiceDig/Voice_EGO_Synthetic_1.json": _doc([
            {"id": "battle_awaken_20101_1", "desc": "Synthetic activation", "dlg": "Synthetic line"},
            {"id": "battle_erosion_20102_1", "desc": "Synthetic corrosion", "dlg": "Synthetic erosion line"},
            {"id": "battle_awaken_20102_2", "desc": "Synthetic activation", "dlg": "Synthetic second line"},
            {"id": "battle_overdrive_20102_1-1", "desc": "Synthetic frenzy", "dlg": "Synthetic frenzy line"},
        ]),
        "EGOVoiceDig/Voice_EGO_Common_998.json": _doc([
            {"id": "battle_awaken_201011_1", "desc": "", "dlg": "Synthetic staged line"},
            # wiersz wspólny bez id karty — nie ma przypisania, więc nie ma go w Czytankach (D-20)
            {"id": "9SV-EGO-01", "desc": "", "dlg": "Synthetic unassigned common line"},
        ]),
        "EGOVoiceDig/Voice_EGO_Enemy_999.json": _doc([
            # id karty w tabeli wrogów: kwestia należy do Grzesznika z id karty (20101 → 1)
            {"id": "battle_awaken_20101_1", "desc": "Synthetic activation", "dlg": "Synthetic enemy card line"},
            # wiersze wrogów bez id karty — pomijane, nie ma osobnej sekcji (D-20, E-135)
            {"id": "battle_ak_8105_1-02", "desc": "", "dlg": "Synthetic unassigned enemy line"},
            {"id": "battle_special_1", "desc": "", "dlg": "Synthetic unassigned special line"},
        ]),
    }
    return {f"Localize/en/EN_{name}": data for name, data in files.items()}


def _static_tree(base: Path) -> Path:
    root = base / "static-data"
    for folder in ("personality", "ego", "skill"):
        (root / folder).mkdir(parents=True, exist_ok=True)
    (root / "ego" / "ego-1.json").write_bytes(_static([
        {"id": 20101, "egoType": "ZAYIN", "awakeningSkillId": 2010111, "awakeningPassiveList": [2010111]},
        {"id": 20102, "egoType": "TETH", "awakeningSkillId": 2010211, "corrosionSkillId": 2010221,
         "awakeningPassiveList": [2010211, 2010212],
         "additionalList": [{"level": 1, "additionalList": [
             {"awakeningSkillId": 2010212, "corrosionSkillId": 2010221, "requirementList": []}]}]},
        {"id": 201011, "awakeningSkillId": 2010112},
    ]))
    (root / "skill" / "ego-skill-1.json").write_bytes(_static([
        {"id": 2010111, "skillType": "EGO_AWAKEN", "requireIDList": [],
         "skillData": [{"gaksungLevel": 1, "attributeType": "CRIMSON", "atkType": "SLASH",
                        "defaultValue": 10, "coinList": [{"scale": 5}], "targetNum": 1}]},
        {"id": 2010112, "skillType": "EGO_AWAKEN", "requireIDList": [],
         "skillData": [{"gaksungLevel": 1, "attributeType": "CRIMSON", "atkType": "SLASH",
                        "defaultValue": 12, "coinList": [{"scale": 5}], "targetNum": 1}]},
        {"id": 2010211, "skillType": "EGO_AWAKEN", "requireIDList": ["CheckAwakenLevel2"],
         "skillData": [{"gaksungLevel": 1, "attributeType": "CRIMSON", "atkType": "SLASH",
                        "defaultValue": 10, "coinList": [{"scale": 5}], "targetNum": 1}]},
        {"id": 2010212, "skillType": "EGO_AWAKEN", "requireIDList": [],
         "skillData": [{"gaksungLevel": 1, "attributeType": "CRIMSON", "atkType": "SLASH",
                        "defaultValue": 8, "coinList": [{"scale": 4}], "targetNum": 3}]},
        {"id": 2010221, "skillType": "EGO_EROSION", "requireIDList": [],
         "skillData": [{"gaksungLevel": 1, "attributeType": "CRIMSON", "atkType": "SLASH",
                        "defaultValue": 20, "coinList": [{"scale": 5}], "targetNum": 1}]},
    ]))
    return root


class BuildEgoTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name)
        for name, data in _localize().items():
            path = base / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        self.static = StaticData(_static_tree(base))
        self.snapshot = Snapshot.open(base)
        self.library = Library(self.static, Texts(self.snapshot, "en"))

    def tearDown(self) -> None:
        self._tmp.cleanup()
        self.snapshot.close()

    def _file(self) -> str:
        _, text = self.library.sinner_file(1, "en")
        return text

    def test_passive_sections_come_from_awakening_passive_list(self) -> None:
        text = self._file()
        self.assertIn("#### Pasywka: Synthetic passive", text)
        self.assertIn("Synthetic passive text", text)
        # the flavor line of the passive is shown in italics
        self.assertIn("*Synthetic flavor line*", text)
        # a card binds two rows under one name: the extended one is marked
        self.assertIn("#### Pasywka: Synthetic passive two", text)
        self.assertIn("#### Pasywka: Synthetic passive two (wersja rozszerzona)", text)
        self.assertIn("*Skrót: Synthetic summary*", text)

    def test_swapped_skill_is_labelled_separately_from_awakening(self) -> None:
        text = self._file()
        self.assertIn("#### Wymiana umiejętności: Synthetic swapped skill", text)
        self.assertIn("Synthetic coin swapped", text)
        self.assertNotIn("Wariant inscenizacyjny: Synthetic swapped skill", text)

    def test_staged_skill_stays_under_the_base_card(self) -> None:
        text = self._file()
        self.assertIn("#### Wariant inscenizacyjny: Synthetic staged", text)
        self.assertIn("Wersja inscenizacyjna z karty", text)
        # the story-only card is not a second catalogue entry (same name, same passives)
        self.assertEqual(text.count("### Synthetic staged card"), 0)
        self.assertEqual(text.count("### Synthetic base card"), 1)

    def test_voice_lines_sit_under_their_card(self) -> None:
        text = self._file()
        # the card of the line, not the variant number („…_2” used to be read as card 2)
        base = text[:text.index("### Synthetic swapped card")]
        self.assertIn("*Kwestie bojowe tej karty:*", base)
        self.assertIn("- **Aktywacja E.G.O:** Synthetic line", base)
        self.assertIn("Synthetic staged line", base)
        swapped = text[text.index("### Synthetic swapped card"):]
        self.assertIn("- **Erozja E.G.O:** Synthetic erosion line", swapped)
        self.assertIn("- **E.G.O w szale:** Synthetic frenzy line", swapped)
        # the story-only card's line is shown once, under the base card, not twice
        self.assertEqual(text.count("Synthetic staged line"), 1)
        self.assertNotIn("## Kwestie E.G.O", text)

    def test_card_type_sits_on_the_line_under_the_title(self) -> None:
        # typ karty = klasa zagrożenia z pola ``egoType`` tabeli ``ego`` (E-130),
        # zapis grą, wersaliki; tag = ``abName`` (źródło karty) tuż przy typie (E-131);
        # przydzielenie sezonowe zostaje na tej samej linii
        text = self._file()
        # karta podstawowa: ``abName`` = imię Grzesznika, więc tagu nie ma
        self.assertIn("### Synthetic base card\nZAYIN · Standard", text)
        self.assertIn("### Synthetic swapped card\nTETH · Synthetic Teddy · Standard", text)
        # karta spoza lustra StaticData nie ma ani typu, ani przydziału → „—”
        self.assertIn("### Synthetic unknown card\n— · —", text)

    def test_unassigned_voice_lines_are_left_out(self) -> None:
        """Kwestia bez przypisania do karty nie trafia do Czytanek wcale (D-20, E-135)."""
        text = self._file()
        self.assertNotIn("Synthetic unassigned common line", text)
        self.assertNotIn("Synthetic unassigned enemy line", text)
        self.assertNotIn("Synthetic unassigned special line", text)
        self.assertNotIn("bez przypisania", text)
        # wiersz tabeli wrogów z id karty trafia pod kartę swojego Grzesznika
        self.assertIn("- **Aktywacja E.G.O:** Synthetic enemy card line", text)
        self.assertEqual(text.count("Synthetic enemy card line"), 1)

    def test_staged_skill_is_not_attached_to_the_base_card(self) -> None:
        # The staged skill 2010112 exists only under the story-only card 201011: a prefix
        # match ("201011" starts with "20101") would pull it into the base card 20101.
        text = self._file()
        staged_only = [line for line in text.splitlines() if line.startswith("#### Wariant inscenizacyjny")]
        self.assertEqual(len(staged_only), 1)
        self.assertEqual(self.library.staged, {2010112: 201011})


if __name__ == "__main__":
    unittest.main()
