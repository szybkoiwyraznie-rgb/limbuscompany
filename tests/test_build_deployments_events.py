"""Tests for the choice events (``AbEvents``) in the deployment Czytanka (E-096).

Invented Localize/StaticData in the game's layout; every string is made up
(``Synthetic …``) so no game text leaks into the test suite.
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.build_deployments import Renderer, _ab_event_maps, _render_events, _uid2static, _unit_events
from tools.lcb_text import Texts
from tools.localize import Snapshot
from tools.static_data import StaticData


def _doc(rows: list[dict]) -> bytes:
    return json.dumps({"dataList": rows}, ensure_ascii=False).encode("utf-8")


class DeploymentEventTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name)
        files = {
            "AbEvents.json": _doc([
                {"id": 900101, "title": "합성선택지1", "prevDesc": "Synthetic omen",
                 "eventDesc": "Synthetic event line one\\n\\nline two",
                 "behaveDesc": "Synthetic who will act?",
                 "successDesc": ["Synthetic {0} succeeded"], "failureDesc": ["Synthetic {0} failed"]},
                {"id": 900102, "title": "Synthetic Unit", "prevDesc": "합성 선택지 2 예정",
                 "eventDesc": "Synthetic unreferenced", "behaveDesc": "", "successDesc": [], "failureDesc": []},
                {"id": 700101, "title": "Synthetic Titled Choice", "eventDesc": "Synthetic fallback event",
                 "successDesc": [], "failureDesc": []},
            ]),
            "AbEventsResultLog.json": _doc([
                {"id": "900101_syn_success_1_1", "content": "<color=#ebcaa2>[{0}] broke</color>"},
                {"id": "900101_syn_success_1_2", "content": "Synthetic gains {1} stacks"},
                {"id": "900101_syn_failure_1_1", "content": "Synthetic nothing"},
            ]),
        }
        for name, data in files.items():
            path = base / "Localize" / "en" / f"EN_{name}"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        static = base / "static-data"
        (static / "storytheater-main").mkdir(parents=True)
        (static / "abnormality-unit").mkdir(parents=True)
        (static / "abnormality-unit" / "abnormality-unit.json").write_text(json.dumps({"list": [
            {"id": 9001}, {"id": 9002}]}), encoding="utf-8")
        (static / "battle-ab").mkdir(parents=True)
        (static / "battle-ab" / "abbattle1-1.json").write_text(json.dumps({"list": [
            {"id": 100107, "abnormalityEventList": [900101],
             "waveList": [{"unitList": [{"unitID": 9001, "unitCount": 1}]}]},
            # event id 700101 → unit 7001 is not in the battle: first Abnormality gets it
            {"id": 100108, "abnormalityEventList": [700101, 6],
             "waveList": [{"unitList": [{"unitID": 1234}, {"unitID": 9002}]}]},
        ]}), encoding="utf-8")
        self.snapshot = Snapshot.open(base)
        self.texts = Texts(self.snapshot, "en")
        self.static = StaticData(static)

    def tearDown(self) -> None:
        self.snapshot.close()
        self._tmp.cleanup()

    def test_events_indexed_by_battle_rows(self) -> None:
        mapping = _unit_events(self.static, _uid2static(self.static))
        self.assertEqual(mapping[9001], [900101])
        self.assertEqual(mapping[9002], [700101, 6])
        self.assertNotIn(1234, mapping)

    def test_render_story_texts_and_readable_effects(self) -> None:
        events, logs = _ab_event_maps(self.texts)
        out: list[str] = []
        _render_events(out, Renderer(self.texts, "pl"), [900101, 6, 900102], events, logs, "pl", "#####",
                       "Synthetic Unit")
        text = "\n".join(out)
        self.assertIn("##### Punkty wyboru (wydarzenia wyboru)", text)
        self.assertIn("**Punkt wyboru 1** *(`AbEvents` 900101)*", text)  # Korean dev title hidden
        self.assertIn("*Zapowiedź:* Synthetic omen", text)
        self.assertIn("> Synthetic event line one\n>\n> line two", text)
        self.assertIn("*Wybór:* Synthetic who will act?", text)
        self.assertIn("*Sukces:* Synthetic ‹imię› succeeded", text)
        self.assertIn("*Efekt:* [‹…›] broke", text)  # {0} in result logs is not the Sinner
        self.assertNotIn("{1}", text)
        self.assertIn("*Porażka:* Synthetic ‹imię› failed", text)
        self.assertIn("*Efekt:* Synthetic nothing", text)
        # second rendered event: title equal to the unit name and Korean omen are hidden
        self.assertIn("**Punkt wyboru 2** *(`AbEvents` 900102)*", text)
        self.assertNotIn("합성", text)

    def test_title_shown_when_meaningful(self) -> None:
        events, logs = _ab_event_maps(self.texts)
        out: list[str] = []
        _render_events(out, Renderer(self.texts, "pl"), [700101], events, logs, "pl", "#####", "Other")
        self.assertIn("**Punkt wyboru 1** — Synthetic Titled Choice *(`AbEvents` 700101)*", "\n".join(out))

    def test_no_section_without_localized_events(self) -> None:
        events, logs = _ab_event_maps(self.texts)
        out: list[str] = []
        _render_events(out, Renderer(self.texts, "pl"), [6], events, logs, "pl", "#####")
        self.assertEqual(out, [])


if __name__ == "__main__":
    unittest.main()
