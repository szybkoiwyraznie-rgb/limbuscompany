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

from tools.korekta_ai import (apply_rules, apply_substitutions, fix_artifacts, load_map, load_substitutions,
                              rules_for_file, scope_match)
from tools import terminy_tlumacza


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

    def test_stagger_noun_and_plural_forms(self) -> None:
        # E-125: rzeczownik 흐트러짐 (nagłówek stanu) i mianownik l. mn. bez końcówki
        self.assertEqual(fix("OSZOŁOMIENIE", "흐트러짐"), "PRZEŁAMANIE")
        self.assertEqual(fix("Oszołomienie", "흐트러짐"), "Przełamanie")
        self.assertEqual(fix("oszołomieni sojusznicy", "흐트러짐 상태인 아군"), "przełamani sojusznicy")
        self.assertEqual(fix("Oszłamia lub zabija losowy cel.", "무작위 상대를 흐트러뜨리거나 처치한다"), "Przełamuje lub zabija losowy cel.")

    def test_stun_and_heart_untouched(self) -> None:
        # 기절 Stun to inny termin; 흐트러진 마음 to nazwa własna
        self.assertEqual(fix("Ogłuszenie", "기절"), "Ogłuszenie")
        self.assertEqual(fix("Rozchwiane serce", "흐트러진 마음"), "Rozchwiane serce")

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

    def test_k25_table_loads(self) -> None:
        table = Path(__file__).resolve().parent.parent / "paczki_ai" / "K25_reszty_po_regulach.tsv"
        rules = load_substitutions(table)
        self.assertGreaterEqual(len(rules), 15)
        counts: collections.Counter = collections.Counter()
        entry = ("Bufs.json", "dataList[id=ParadeConcentration].summary")
        self.assertEqual(
            apply_substitutions("Osobowości <La Manchaland> otrzymują mniej obrażeń", "라만차랜드 소속이면, 피해량 감소",
                                rules, counts, *entry),
            "Tożsamości <La Manchaland> otrzymują mniej obrażeń")
        self.assertEqual(
            apply_substitutions("Komnata Skazańca", "죄인의 방", rules, counts, "DungeonNode1-8.json", "x.title"),
            "Komnata Potępionych")
        # zakres KR: poza 우울 / 인격 / 브랜드 매니저 reguła nie działa
        self.assertEqual(
            apply_substitutions("Komnata Skazańca", "다른 방", rules, counts, "DungeonNode1-8.json", "x.title"),
            "Komnata Skazańca")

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


class ScopeTests(unittest.TestCase):
    """Zakresy reguł podmian: ^plik :: adres, alternatywy | , koniunkcja & , negacja ! (E-107)."""

    def rules(self, text: str):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "r.tsv"
            p.write_text(text, encoding="utf-8")
            return load_substitutions(p)

    def test_exact_entry_scope(self) -> None:
        rules = self.rules("^A.json :: dataList[id=1].name\t\\AStara\\Z\tNowa\n")
        counts: collections.Counter = collections.Counter()
        self.assertEqual(apply_substitutions("Stara", "x", rules, counts, "A.json", "dataList[id=1].name"), "Nowa")
        self.assertEqual(apply_substitutions("Stara", "x", rules, counts, "A.json", "dataList[id=2].name"), "Stara")
        self.assertEqual(apply_substitutions("Stara", "x", rules, counts, "B.json", "dataList[id=1].name"), "Stara")
        self.assertEqual(len(rules_for_file(rules, "A.json", ["x"])), 1)
        self.assertEqual(rules_for_file(rules, "B.json", ["x"]), [])

    def test_alternatives_and_negation(self) -> None:
        sc = "가나 | [Tok] & !@Story/ & !다라"
        self.assertTrue(scope_match(sc, "가나 마", "A.json", "a"))
        self.assertTrue(scope_match(sc, "[Tok] 1", "A.json", "a"))
        self.assertFalse(scope_match(sc, "마바", "A.json", "a"))
        self.assertFalse(scope_match(sc, "가나", "Story/A.json", "a"))
        self.assertFalse(scope_match(sc, "가나 다라", "A.json", "a"))
        # sprawdzenie wstępne całego pliku: negacji KR nie rozstrzyga, negację pliku tak
        self.assertTrue(scope_match(sc, "가나 다라", "A.json", None))
        self.assertFalse(scope_match(sc, "가나", "Story/A.json", None))


class TerminyTlumaczaTests(unittest.TestCase):
    """K16: terminy statusów i opisy wyborów według Tłumacza (syntetyczne zdania)."""

    def test_choice_descriptions(self) -> None:
        f = terminy_tlumacza.opis_wyboru
        self.assertEqual(f("선택 시, 진동 E.G.O GIFT 획득"), "Po wyborze otrzymujesz E.G.O Gift (Drżenie)")
        self.assertEqual(f("분노 · 색욕 유리 판정 성공 시, 화상 E.G.O GIFT 획득"),
                         "Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (Oparzenie)")
        self.assertEqual(f("탐식 · 오만 유리 판정 진행 시, 범용 E.G.O GIFT 획득"),
                         "Test z ułatwieniem (Obżarstwo · Pycha): otrzymujesz E.G.O Gift (uniwersalny)")
        self.assertEqual(f("전투 승리 시, 파열 E.G.O GIFT · 충전 E.G.O GIFT 획득"),
                         "Po wygranej walce otrzymujesz E.G.O Gift (Rozerwanie) i E.G.O Gift (Ładunek)")
        self.assertEqual(f("전투 승리 시, 출혈 E.G.O GIFT 2종 획득"),
                         "Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Krwawienie)")
        self.assertEqual(f("E.G.O GIFT 획득"), "Otrzymujesz E.G.O Gift")
        self.assertIsNone(f("선택 시, 기물 획득"))

    def test_term_rules(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "k16.tsv"
            lines = ["\t".join(r) for r in terminy_tlumacza.OGOLNE + terminy_tlumacza.statusy()]
            p.write_text("\n".join(lines) + "\n", encoding="utf-8")
            rules = load_substitutions(p)
        c: collections.Counter = collections.Counter()

        def sub(pl: str, kr: str, f: str = "Bufs.json") -> str:
            return apply_substitutions(pl, kr, rules, c, f, "a")

        self.assertEqual(sub("Nakłada 2 Podpalenia", "화상 2 부여"), "Nakłada 2 Oparzenia")
        self.assertEqual(sub("Szczególny Wstrząs i Licznik Wstrząsu", "특수 진동"), "Szczególne Drżenie i Licznik Drżenia")
        self.assertEqual(sub("Szczególne Ładowanie, 3 Licznika Ładowania", "충전"), "Szczególny Ładunek, 3 Licznika Ładunku")
        self.assertEqual(sub("Umiejętności Kłucia, obrażenia Obuchowe", "관통 타격"),
                         "Umiejętności Przebicia, obrażenia Uderzenia")
        self.assertEqual(sub("Kup 2 Dary E.G.O. Daje podarunek E.G.O Charge", "기프트"),
                         "Kup 2 E.G.O Gift. Daje E.G.O Gift (Ładunek)")
        self.assertEqual(sub("Ampułka Korporacji K i Korp. W.", ""), "Ampułka K Corp. i W Corp.")
        # bez terminu KR / w narracji — bez zmian
        self.assertEqual(sub("Wstrząs Mózgu", "뇌진탕"), "Wstrząs Mózgu")
        self.assertEqual(sub("Podpalenie", "화상", "StoryData/S1.json"), "Podpalenie")
        self.assertEqual(sub("Rozdarcie przestrzeni", "공간 절단 파열"), "Rozdarcie przestrzeni")
        self.assertEqual(sub("Szlachetna Duma", "고귀한 품격 오만"), "Szlachetna Duma")


try:  # Morfeusz 2 — opcjonalny, tylko dla generatora K15
    import morfeusz2  # noqa: F401
    HAS_MORFEUSZ = True
except ImportError:
    HAS_MORFEUSZ = False


class OdmianaNazwTests(unittest.TestCase):
    def test_declension(self) -> None:
        """Moduł importuje się bez Morfeusza (zależność generatora); z Morfeuszem — odmiana."""
        from tools import odmiana_nazw as odm
        self.assertTrue(callable(odm.odmien))
        if not HAS_MORFEUSZ:  # CI: bez morfeusz2 — sprawdzamy tylko leniwy import
            return
        self.assertEqual(odm.odmien("Spętany Król", "gen"), "Spętanego Króla")
        self.assertEqual(odm.odmien("Złota godzina", "acc"), "Złotą godzinę")
        self.assertIsNone(odm.wszystkie_formy("Zmiażdżyć kości"))


if __name__ == "__main__":
    unittest.main()
