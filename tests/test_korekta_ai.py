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

import tempfile

from tools.korekta_ai import apply_rules, apply_substitutions, fix_artifacts, load_map, load_substitutions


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


class MapTests(unittest.TestCase):
    def test_map_skips_comments_and_one_to_one_rows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "mapa.tsv"
            path.write_text(
                "# komentarz\n"
                "칼\tBlade\tOstrze\tB01\n"
                "축제\tHora de Fiesta\tHora de Fiesta\tB01\n"
                "줄\tA\\nB\tX\\nY\tB01\n",
                encoding="utf-8",
            )
            self.assertEqual(load_map(path), {("칼", "Blade"): "Ostrze", ("줄", "A\nB"): "X\nY"})

    def test_map_conflict_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "mapa.tsv"
            path.write_text("칼\tBlade\tOstrze\tB01\n칼\tBlade\tKlinga\tB01\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_map(path)

    def test_b01_table_loads(self) -> None:
        table = Path(__file__).resolve().parent.parent / "paczki_ai" / "B01_nazwy_pasywek.tsv"
        mapping = load_map(table)
        self.assertGreater(len(mapping), 1000)
        self.assertEqual(mapping[("살수", "Slayer")], "Salsu")


class SubstitutionTests(unittest.TestCase):
    def rules(self, text: str):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "podmiany.tsv"
            path.write_text(text, encoding="utf-8")
            return load_substitutions(path)

    def test_scope_kinds(self) -> None:
        rules = self.rules(
            "# komentarz\n"
            "*\t(?m)^— tekst\\] \t\tprzeciek\n"
            "아비\t\\bOjciec Kciuka\\b\tPiastun z Kciuka\tK06\n"
            "=칼 획득 시\t(?s)\\A.*\\Z\tZdobądź Ostrze\tK06\n"
        )
        counts: collections.Counter = collections.Counter()
        self.assertEqual(apply_substitutions("— tekst] Ojciec Kciuka", "엄지 아비", rules, counts), "Piastun z Kciuka")
        self.assertEqual(apply_substitutions("Ojciec Kciuka", "엄지 제자", rules, counts), "Ojciec Kciuka")
        self.assertEqual(apply_substitutions("Zdobądź Klingę", "칼 획득 시", rules, counts), "Zdobądź Ostrze")
        self.assertEqual(apply_substitutions("Zdobądź Klingę", "큰 칼 획득 시", rules, counts), "Zdobądź Klingę")
        self.assertEqual(counts["podmiany"], 3)

    def test_bad_row_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.rules("*\tsam wzorzec\n")

    def test_k06_table_loads(self) -> None:
        table = Path(__file__).resolve().parent.parent / "paczki_ai" / "K06_nazwy_tlumacza_w_tekstach.tsv"
        rules = load_substitutions(table)
        self.assertGreater(len(rules), 400)
        counts: collections.Counter = collections.Counter()
        self.assertEqual(apply_substitutions("Dom Pajęczyn: Ojciec Zastępczy Kciuka", "거미집 엄지 아비", rules, counts),
                         "Dom Pająków: Piastun z Kciuka")

    def test_file_prefix_scope(self) -> None:
        rules = self.rules("@BattleAnnouncerDlg/\t(?m)^„\t\n")
        counts: collections.Counter = collections.Counter()
        self.assertEqual(apply_substitutions("„- Raz\n„- Dwa", "", rules, counts, "BattleAnnouncerDlg/A.json"), "- Raz\n- Dwa")
        self.assertEqual(apply_substitutions("„Cytat”", "", rules, counts, "StoryData/A.json"), "„Cytat”")
        self.assertEqual(apply_substitutions("„Cytat”", "", rules, counts), "„Cytat”")

    def test_k07_announcer_quotes(self) -> None:
        table = Path(__file__).resolve().parent.parent / "paczki_ai" / "K07_cudzyslowy_komentatorow.tsv"
        rules = load_substitutions(table)
        counts: collections.Counter = collections.Counter()
        f = "BattleAnnouncerDlg/Announcer_EpiSode_7.json"
        self.assertEqual(apply_substitutions("„„- Trafienie krytyczne!\n„- Ta bitwa prawie nasza, co?", "", rules, counts, f),
                         "- Trafienie krytyczne!\n- Ta bitwa prawie nasza, co?")
        self.assertEqual(apply_substitutions("„Warstwa została zdjęta...”", "", rules, counts, f), "Warstwa została zdjęta...")
        self.assertEqual(apply_substitutions("Mówi się „zaufanie” — tak.", "", rules, counts, f), "Mówi się „zaufanie” — tak.")


if __name__ == "__main__":
    unittest.main()
