"""Limity długości w pakiecie dla Tłumacza (``tools/package_views.py``), E-140.

Heurystyka ``compute_limit`` liczy 1,25× najdłuższy napis (KR/EN), nie mniej niż
40/120 znaków. W wąskich slotach interfejsu to za dużo — układ gry jest
wymierzony na koreański oryginał, więc takie miejsca dostają jawny limit
(``NARROW_SLOTS``) i to on ląduje w paczce jako ``limit:``.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.package_views import NARROW_SLOTS, compute_limit, narrow_slot_limit, uwagi_lines


class NarrowSlotLimitTests(unittest.TestCase):
    def test_known_ui_slots_have_explicit_limit(self) -> None:
        """Etykiety powiadomień w menu głównym: limit z szerokości zakładki."""
        for ident in ("mainui_event_notice", "mainui_system_notice"):
            addr = f"dataList[id={ident}].content"
            self.assertEqual(narrow_slot_limit([addr]), NARROW_SLOTS[ident])
            self.assertLessEqual(NARROW_SLOTS[ident], 12)

    def test_other_addresses_fall_back_to_heuristic(self) -> None:
        """Poza ``NARROW_SLOTS`` zostaje dotychczasowa heurystyka."""
        self.assertIsNone(narrow_slot_limit(["dataList[id=mainui_gacha_daliynotice].content"]))
        self.assertIsNone(narrow_slot_limit([]))
        self.assertEqual(compute_limit("content", "이벤트 공지", "Event Notifs"), 120)
        self.assertEqual(compute_limit("name", "가", "A"), 40)

    def test_addrs_of_a_file_are_searched(self) -> None:
        """Element zbiorczy (kilka adresów) trafia na limit, gdy którykolwiek jest wąski."""
        addrs = ["dataList[id=other].content", "dataList[id=mainui_system_notice].content"]
        self.assertEqual(narrow_slot_limit(addrs), NARROW_SLOTS["mainui_system_notice"])


class UwagiTests(unittest.TestCase):
    def test_notes_section_from_registry(self) -> None:
        """Uwagi spoza zmian w grze trafiają do README pakietu (E-140)."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "uwagi.json"
            path.write_text(json.dumps({"uwagi": [{
                "plik": "SyntheticUI.json",
                "adres": "dataList[id=synthetic_tab].content",
                "kr": "합성 탭",
                "en": "Synthetic Tab",
                "pl": "Zakładka",
                "limit": 12,
                "powod": "wąska zakładka",
            }]}, ensure_ascii=False), encoding="utf-8")
            lines = uwagi_lines(path)
        text = "\n".join(lines)
        self.assertTrue(text.startswith("## Uwagi do przekładu (poza zmianami w grze)"))
        self.assertIn("`SyntheticUI.json :: dataList[id=synthetic_tab].content`", text)
        self.assertIn("do 12 znaków", text)

    def test_missing_or_empty_registry_gives_no_section(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(uwagi_lines(Path(tmp) / "brak.json"), [])
            empty = Path(tmp) / "puste.json"
            empty.write_text(json.dumps({"uwagi": []}), encoding="utf-8")
            self.assertEqual(uwagi_lines(empty), [])


if __name__ == "__main__":
    unittest.main()
