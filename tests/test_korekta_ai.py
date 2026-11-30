"""Tests for tools/korekta_ai.py — rule tables used by correction packs K04/K05.

Only short invented phrases; checks the Translator-canon substitutions and the
exceptions that must survive (proper names, other KR terms).
"""
from __future__ import annotations

import collections
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.korekta_ai import apply_rules, fix_artifacts


def fix(pl: str, kr: str, en: str = "") -> str:
    return apply_rules(pl, kr, en, collections.Counter())


class ArtifactTests(unittest.TestCase):
    def test_label_leak_removed(self) -> None:
        self.assertEqual(fix_artifacts("— nazwa] Ostrze", "칼", "Blade"), "Ostrze")
        self.assertEqual(
            fix_artifacts("(ulepszenie 2) — moneta 1, efekt 3 — opis] Zadaje obrażenia", "x", "y"),
            "Zadaje obrażenia",
        )

    def test_text_without_leak_unchanged(self) -> None:
        self.assertEqual(fix_artifacts("Zwykły tekst — opis] w środku", "x", "y"), "Zwykły tekst — opis] w środku")


class TermTests(unittest.TestCase):
    def test_stagger_becomes_przelamanie(self) -> None:
        self.assertEqual(fix("Podnosi Próg Oszołomienia o 10%", "흐트러짐 단계"), "Podnosi Próg Przełamania o 10%")
        self.assertEqual(fix("Cel jest Oszołomiony", "흐트러진 상태"), "Cel jest Przełamany")

    def test_gloom_and_envy(self) -> None:
        self.assertEqual(fix("Rezonans Posępności", "우울 공명"), "Rezonans Przygnębienia")
        self.assertEqual(fix("Rezonans Zawiści", "질투 공명"), "Rezonans Zazdrości")

    def test_gloom_proper_name_kept(self) -> None:
        self.assertEqual(fix("Posępny Jęk", "침울한 신음"), "Posępny Jęk")

    def test_railway_not_duplicated(self) -> None:
        self.assertEqual(fix("na Lustrzanej Kolei Załamania", "거울굴절철도"), "na Lustrzanej Kolei Refrakcyjnej")
        self.assertEqual(fix("Kolej Załamania — Linia 1", "거울굴절철도 1호선"), "Lustrzana Kolej Refrakcyjna — Linia 1")

    def test_event_title_hells_chicken(self) -> None:
        self.assertEqual(fix("Piekielny Kurczak", "헬스 치킨"), "Hell’s Chicken")


if __name__ == "__main__":
    unittest.main()
