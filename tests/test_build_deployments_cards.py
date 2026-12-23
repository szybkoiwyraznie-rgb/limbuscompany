"""Tests for the deployment Czytanka: unit traits (“Cechy”) and Anomaly
observation diaries (``AbnormalityGuides*``), E-136.

Invented Localize in the game's layout; every string is made up
(``Synthetic …``) so no game text leaks into the test suite.
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.build_deployments import (Renderer, _ab_guides, _guide_title, _render_guide,
                                     _unit_keywords, threat_caption, unit_tags)
from tools.lcb_text import Texts
from tools.localize import Snapshot


def _doc(rows: list[dict]) -> bytes:
    return json.dumps({"dataList": rows}, ensure_ascii=False).encode("utf-8")


class DeploymentCardTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name)
        files = {
            # tagi jednostek: id wiersza to ``UnitKeyword_<KOD>``
            "UnitKeyword.json": _doc([
                {"id": "UnitKeyword_BACK_STREET", "content": "Synthetic Backstreets"},
                {"id": "UnitKeyword_ATL", "content": "Synthetic Alliance"},
                {"id": "UnitKeyword_EGO_EQUIPMENT", "content": "Synthetic Gear"},
                {"id": "UnitKeyword_CLAN", "content": ""},  # kod techniczny (bez nazwy)
            ]),
            # dzienniki obserwacji Anomalii
            "AbnormalityGuides.json": _doc([
                {"id": 8001, "codeName": "F-04-03-04", "name": "Synthetic Apple", "clue": "Clue",
                 "storyList": [{"level": 0, "story": "Synthetic first entry\n\nsecond line"}]},
                {"id": 8002, "codeName": "T-01-02", "name": "Synthetic Calendar", "clue": "Synthetic hint",
                 "storyList": [{"level": 1, "story": "Synthetic later entry"},
                               {"level": 0, "story": "Synthetic earlier entry"}]},
                {"id": 8003, "codeName": "??-??-??-??", "name": "Synthetic Unknown",
                 "storyList": [{"level": 0, "story": "Synthetic hidden class entry"}]},
                {"id": 8004, "codeName": "L-04-14-53", "name": "???",
                 "storyList": [{"level": 0, "story": "Synthetic unnamed entry"}]},
                {"id": 800101, "desc": "Synthetic Core"},  # wiersz części — nie dziennik
            ]),
            # kolejny plik tego samego typu: dalszy wpis do tej samej Anomalii
            "AbnormalityGuides-a1c5p1.json": _doc([
                {"id": 8001, "storyList": [{"level": 1, "story": "Synthetic second entry"}]},
            ]),
        }
        for name, data in files.items():
            path = base / "Localize" / "en" / f"EN_{name}"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        self.snapshot = Snapshot.open(base)
        self.texts = Texts(self.snapshot, "en")

    def tearDown(self) -> None:
        self.snapshot.close()
        self._tmp.cleanup()

    def test_tags_from_keywords_and_associations(self) -> None:
        """Cechy = ``unitKeywordList`` + ``associationList``; kody bez nazwy gry
        pomijane, ``X_CORP`` bez wpisu → „X Corp.”, bez powtórzeń (E-136)."""
        keywords = _unit_keywords(self.texts)
        row = {"unitKeywordList": ["BACK_STREET", "CLAN"],
               "associationList": ["ATL", "N_CORP", "ATL"]}
        self.assertEqual(unit_tags(row, keywords),
                         ["Synthetic Backstreets", "Synthetic Alliance", "N Corp."])
        self.assertEqual(unit_tags({"unitKeywordList": ["CLAN"], "associationList": []}, keywords), [])
        self.assertEqual(unit_tags({}, keywords), [])

    def test_guides_collect_entries_and_skip_parts(self) -> None:
        """Dziennik: wpisy z wszystkich plików ``AbnormalityGuides*``, posortowane
        poziomem; wiersze części (sam ``desc``) i etykieta „Clue” nie trafiają (E-136)."""
        guides = _ab_guides(self.texts)
        self.assertEqual(sorted(guides), [8001, 8002, 8003, 8004])
        self.assertEqual(guides[8001]["code"], "F-04-03-04")
        self.assertEqual(sorted(guides[8001]["stories"]), [0, 1])
        self.assertEqual(guides[8001]["stories"][1], "Synthetic second entry")
        self.assertEqual(guides[8001]["clue"], "")  # „Clue” to sama etykieta pola
        self.assertEqual(guides[8002]["clue"], "Synthetic hint")

    def test_guide_rendered_under_the_card(self) -> None:
        guides = _ab_guides(self.texts)
        out: list[str] = []
        _render_guide(out, Renderer(self.texts, "pl"), "pl", "#####", guides[8002])
        text = "\n".join(out)
        self.assertIn("##### Dziennik obserwacji", text)
        self.assertIn("*T-01-02 · Synthetic Calendar*", text)
        self.assertLess(text.index("**Wpis 1**\n\nSynthetic earlier entry"),
                        text.index("**Wpis 2**\n\nSynthetic later entry"))
        self.assertIn("*Poszlaka:* Synthetic hint", text)
        self.assertNotIn("storyList", text)

    def test_guide_with_paragraph_breaks_and_english_labels(self) -> None:
        guides = _ab_guides(self.texts)
        out: list[str] = []
        _render_guide(out, Renderer(self.texts, "en"), "en", "#####", guides[8001])
        text = "\n".join(out)
        self.assertIn("##### Observation diary", text)
        self.assertIn("**Entry 1**", text)
        # wiersze opisu: jedno \n na wiersz, bez wolnego wiersza i bez twardego
        # złamania — pusta linia z danych gry nie tworzy akapitu (E-141)
        self.assertIn("Synthetic first entry\nsecond line", text)
        self.assertNotIn("Synthetic first entry\n\nsecond line", text)
        self.assertNotIn("  \n", text)
        self.assertNotIn("Clue", text)  # etykieta-pułapka z danych gry nie renderuje się

        out = []
        _render_guide(out, Renderer(self.texts, "pl"), "pl", "#####", {})
        self.assertEqual(out, [])

    def test_unknown_class_or_name_is_not_a_title(self) -> None:
        """Klasa „??-??-??-??” i nazwa-zaślepka „???” nie trafiają do wiersza
        tytułu dziennika (karta nad nim niesie nazwę jednostki) — E-136."""
        renderer = Renderer(self.texts, "pl")
        guides = _ab_guides(self.texts)
        self.assertEqual(_guide_title(guides[8003], renderer), "Synthetic Unknown")
        self.assertEqual(_guide_title(guides[8004], renderer), "L-04-14-53")
        self.assertEqual(_guide_title({"code": "??-??-??-??", "name": "???"}, renderer), "")
        out: list[str] = []
        _render_guide(out, renderer, "pl", "#####", guides[8003])
        self.assertNotIn("??", "\n".join(out))

    def test_stats_table_traits_row(self) -> None:
        """„Cechy” to pierwszy wiersz tabeli; bez tagów „—”, bez argumentu — brak (E-136)."""
        renderer = Renderer(self.texts, "pl")
        rows = renderer.stats_table({"level": 5, "hp": {"defaultStat": 10}}, None, ["Synthetic Gear"])
        self.assertEqual(rows[2], "| Cechy | Synthetic Gear |")
        rows = renderer.stats_table({"level": 5}, None, [])
        self.assertEqual(rows[2], "| Cechy | — |")
        rows = renderer.stats_table({"level": 5})
        self.assertTrue(all("Cechy" not in row for row in rows))

    def test_stats_table_without_threat_row(self) -> None:
        """Klasa zagrożenia nie jest wierszem tabeli — stoi pod nazwą (E-139)."""
        renderer = Renderer(self.texts, "pl")
        rows = renderer.stats_table({"level": 5}, None, ["Synthetic Gear"])
        self.assertEqual(rows[2], "| Cechy | Synthetic Gear |")
        self.assertTrue(all("Klasa zagrożenia" not in row for row in rows))
        self.assertTrue(all("WAW" not in row for row in rows))

    def test_threat_caption(self) -> None:
        """Wiersz pod nazwą Anomalii: klasa · kod Kompendium, jak w kartach E.G.O."""
        self.assertEqual(threat_caption({"classType": "WAW"}, {"code": "F-04-03-04"}),
                         "WAW · F-04-03-04")
        self.assertEqual(threat_caption({"classType": "ZYAIN"}, None), "ZYAIN")
        self.assertEqual(threat_caption({"classType": "TETH"}, {"code": "??-??-??-??"}), "TETH")
        self.assertEqual(threat_caption({"classType": "HE"}, {"code": ""}), "HE")
        self.assertEqual(threat_caption({}, {"code": "S-08-04-01"}), "S-08-04-01")
        self.assertEqual(threat_caption({}, {}), "")
        self.assertEqual(threat_caption({"classType": "  "}, None), "")


if __name__ == "__main__":
    unittest.main()
