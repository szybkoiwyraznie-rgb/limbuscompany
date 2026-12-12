"""Synthetic tests for the single AI procedure (D-13).

* ``export_zwrotka_ai`` writes the official ``widoki`` format: ``--tryb puste``
  (work file, never StoryData, never translator entries), ``--tryb ai`` and
  ``--bazowy`` (only differences), round trip through ``import_zwrotki --ai``
  including the literal ``\\n`` → line-break normalization;
* ``rebuild_store`` replays ``zwrotki/REJESTR.json`` in order, keeps Translator
  priority regardless of order, detects any write that bypassed the importer and
  rejects malformed registries.
"""

from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from tools import export_zwrotka_ai, import_zwrotki, rebuild_store, story_index


def _write_json(path: Path, doc: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _fill(md_text: str, mapping: dict[str, str]) -> str:
    out, last_en = [], ""
    for line in md_text.splitlines():
        if line.startswith("   EN:"):
            last_en = line[len("   EN:"):].strip()
        if line.rstrip() == "   PL:" and last_en in mapping:
            line = f"   PL: {mapping[last_en]}"
        out.append(line)
    return "\n".join(out) + "\n"


class StoreRegistryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        sd = self.root / "static-data"
        _write_json(sd / "storytheater-main" / "main.json", {"list": [{
            "chapterId": 1, "subChapterId": 100,
            "storyList": [{"id": 1, "storyId": "S001B", "nodeId": 10001, "stageDetail": "Before"}]}]})
        for sub in ("skill", "personality", "personality-passive", "passive"):
            _write_json(sd / sub / "empty.json", {"list": []})
        self.snap = self.root / "localize"
        for lang in ("kr", "en"):
            p = f"{lang.upper()}_"
            k = lang == "kr"
            _write_json(self.snap / lang / "StoryData" / f"{p}S001B.json", {"dataList": [
                {"id": 1, "model": "m", "teller": "가이드" if k else "Guide", "content": "길" if k else "Path"}]})
            _write_json(self.snap / lang / f"{p}MainUIText.json", {"dataList": [
                {"id": "ok", "content": "확인" if k else "Confirm"},
                {"id": "no", "content": "취소" if k else "Cancel"},
                {"id": "multi", "content": "첫째\n둘째" if k else "First\nSecond"},
            ]})
            _write_json(self.snap / lang / "PersonalityVoiceDlg" / f"{p}Voice_1.json", {"dataList": [
                {"id": "v1", "desc": "대화 1" if k else "Conversation 1", "dlg": "안녕" if k else "Hello"}]})
        self.index_manifest = self.root / "MANIFEST.json"
        _write_json(self.index_manifest, {"localize": {
            "zrodlo": "syntetyczny (build Steam 990001)",
            "jezyki": {"kr": {"sha256": "aa" * 32}, "en": {"sha256": "bb" * 32}}}})
        from tools.localize import Snapshot
        from tools.static_data import StaticData
        self.story_idx = self.root / "indeks_fabuly.json"
        with Snapshot.open(self.snap) as s:
            _write_json(self.story_idx, story_index.build(StaticData(sd), s))
        self.tl = self.root / "tlumaczenie"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _import(self, path: Path, origin: str, out: Path | None = None) -> import_zwrotki.ImportReport:
        return import_zwrotki.import_returns(
            [path], localize_path=self.snap, story_index_path=self.story_idx,
            index_manifest_path=self.index_manifest, tlumaczenie_dir=out or self.tl, origin=origin)

    def _export(self, *args: str) -> int:
        with contextlib.redirect_stdout(io.StringIO()):
            return export_zwrotka_ai.main([*args, "--localize", str(self.snap), "--tlumaczenie", str(self.tl)])

    def _entries(self, logical: str, tl: Path | None = None) -> dict:
        return json.loads(((tl or self.tl) / "pliki" / logical).read_text(encoding="utf-8"))["entries"]

    def test_export_empty_fill_import_and_ai_roundtrip(self) -> None:
        work = self.root / "work"
        self.assertEqual(self._export("--tryb", "puste", "--id", "B01", "--tytul", "t", "--out", str(work)), 0)
        text = "".join(p.read_text(encoding="utf-8") for p in sorted(work.glob("*.md")))
        self.assertNotIn("StoryData", text)            # fabuła nigdy nie trafia do pracy AI
        self.assertIn("źródło: MainUIText.json :: dataList[id=multi].content", text)
        self.assertIn("   EN: First\\nSecond", text)
        for md in work.glob("*.md"):
            md.write_text(_fill(md.read_text(encoding="utf-8"), {
                "Confirm": "Potwierdź", "Cancel": "Anuluj", "First\\nSecond": "Pierwszy\\nDrugi",
                "Conversation 1": "Rozmowa #1", "Hello": "Cześć"}), encoding="utf-8")
        report = self._import(work, import_zwrotki.ORIGIN_AI)
        self.assertEqual(report.errors, [])
        ui = self._entries("MainUIText.json")
        self.assertEqual(ui["dataList[id=multi].content"]["pl"], "Pierwszy\nDrugi")
        self.assertEqual(ui["dataList[id=ok].content"]["origin"], "ai")

        # wpis Tłumacza nie trafia do eksportu ai ani puste
        tr = self.root / "tr.md"
        tr.write_text(
            "# t\n\n1. [x] 취소\n   źródło: MainUIText.json :: dataList[id=no].content\n"
            "   EN: Cancel\n   PL: Rezygnuj\n", encoding="utf-8")
        self.assertEqual(self._import(tr, import_zwrotki.ORIGIN_TRANSLATOR).errors, [])
        out_ai = self.root / "ai"
        self.assertEqual(self._export("--tryb", "ai", "--id", "A01", "--tytul", "t", "--out", str(out_ai)), 0)
        ai_text = "".join(p.read_text(encoding="utf-8") for p in out_ai.glob("*.md"))
        self.assertNotIn("Rezygnuj", ai_text)
        self.assertIn("PL: Potwierdź", ai_text)

        # eksport ai → import do pustego magazynu odtwarza wpisy AI
        fresh = self.root / "fresh"
        self.assertEqual(self._import(out_ai, import_zwrotki.ORIGIN_AI, fresh).errors, [])
        self.assertEqual(self._entries("MainUIText.json", fresh)["dataList[id=multi].content"]["pl"], "Pierwszy\nDrugi")

        # --bazowy: tylko różnice wobec magazynu odniesienia
        diff_dir = self.root / "diff"
        with contextlib.redirect_stdout(io.StringIO()):
            rc = export_zwrotka_ai.main(["--tryb", "ai", "--id", "R01", "--tytul", "t", "--out", str(diff_dir),
                                         "--bazowy", str(fresh), "--localize", str(self.snap),
                                         "--tlumaczenie", str(self.tl)])
        self.assertEqual(rc, 1)  # brak różnic → nic nie zapisano
        self.assertFalse(any(diff_dir.glob("*.md")) if diff_dir.exists() else False)

    def test_literal_backslash_n_is_normalized_by_importer(self) -> None:
        store = import_zwrotki.TranslationStore.load(self.tl)
        store.set_leaf("MainUIText.json", "dataList[id=multi].content", "Pierwszy\\nDrugi",
                       "첫째\n둘째", "First\nSecond", origin=import_zwrotki.ORIGIN_AI)
        store.save_atomic({})
        out = self.root / "fix"
        self.assertEqual(self._export("--tryb", "ai", "--id", "R02", "--tytul", "t", "--out", str(out)), 0)
        fixed = self.root / "fixed"
        self.assertEqual(self._import(out, import_zwrotki.ORIGIN_AI, fixed).errors, [])
        self.assertEqual(self._entries("MainUIText.json", fixed)["dataList[id=multi].content"]["pl"], "Pierwszy\nDrugi")

    def _registry(self, entries: list[dict]) -> Path:
        reg = self.root / "zwrotki" / "REJESTR.json"
        _write_json(reg, {"format": rebuild_store.REGISTRY_FORMAT, "zwrotki": entries})
        return reg

    def _rebuild(self, reg: Path, out: Path) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            rebuild_store.rebuild(reg, out, root=self.root, localize=self.snap,
                                  story_index=self.story_idx, index_manifest=self.index_manifest)

    def test_rebuild_order_priority_and_bypass_detection(self) -> None:
        z = self.root / "zwrotki"
        (z / "ai").mkdir(parents=True)
        (z / "tlumacz").mkdir(parents=True)
        (z / "ai" / "P01_ui.md").write_text(
            "# a\n\n1. [AI · content] 확인\n   źródło: MainUIText.json :: dataList[id=ok].content\n"
            "   EN: Confirm\n   PL: OK\n\n2. [AI · content] 취소\n   źródło: MainUIText.json :: dataList[id=no].content\n"
            "   EN: Cancel\n   PL: Anuluj\n", encoding="utf-8")
        (z / "ai" / "K01_fix.md").write_text(
            "# k\n\n1. [AI · content] 확인\n   źródło: MainUIText.json :: dataList[id=ok].content\n"
            "   EN: Confirm\n   PL: Potwierdź\n", encoding="utf-8")
        (z / "tlumacz" / "LC_PL1.md").write_text(
            "# t\n\n1. [x] 취소\n   źródło: MainUIText.json :: dataList[id=no].content\n"
            "   EN: Cancel\n   PL: Rezygnuj\n", encoding="utf-8")
        reg = self._registry([
            {"id": "LC_PL1", "pochodzenie": "tlumacz", "sciezki": ["zwrotki/tlumacz/LC_PL1.md"]},
            {"id": "P01", "pochodzenie": "ai", "sciezki": ["zwrotki/ai/P[0-9][0-9]_*.md"]},
            {"id": "K01", "pochodzenie": "ai", "sciezki": ["zwrotki/ai/K01_fix.md"]},
        ])
        built = self.root / "build" / "magazyn"
        self._rebuild(reg, built)
        ui = self._entries("MainUIText.json", built)
        self.assertEqual(ui["dataList[id=ok].content"]["pl"], "Potwierdź")       # późniejsza AI wygrywa z AI
        self.assertEqual(ui["dataList[id=no].content"]["pl"], "Rezygnuj")        # Tłumacz wygrywa zawsze
        self.assertNotIn("origin", ui["dataList[id=no].content"])
        manifest = json.loads((built / "MANIFEST.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["steam_buildid"], "990001")

        import shutil
        shutil.copytree(built, self.tl)
        self.assertEqual(rebuild_store.compare_dirs(built, self.tl), [])
        # zapis z pominięciem importera = różnica
        store = import_zwrotki.TranslationStore.load(self.tl)
        store.set_leaf("MainUIText.json", "dataList[id=ok].content", "Ręcznie", "확인", "Confirm",
                       origin=import_zwrotki.ORIGIN_AI)
        store.save_atomic(json.loads(self.index_manifest.read_text(encoding="utf-8")))
        self.assertTrue(any("MainUIText.json" in d for d in rebuild_store.compare_dirs(built, self.tl)))

    def test_registry_validation(self) -> None:
        bad = [
            [],
            [{"id": "X", "pochodzenie": "inne", "sciezki": ["a"]}],
            [{"id": "X", "pochodzenie": "ai", "sciezki": ["../poza"]}],
            [{"id": "X", "pochodzenie": "ai", "sciezki": ["zwrotki/ai/brak*.md"]}],
        ]
        for entries in bad:
            with self.subTest(entries=entries):
                with self.assertRaises(rebuild_store.RegistryError):
                    rebuild_store.load_registry(self._registry(entries), self.root)

    def test_export_rejects_bad_id_and_nonempty_out(self) -> None:
        out = self.root / "o"
        out.mkdir()
        (out / "x.md").write_text("x", encoding="utf-8")
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                self._export("--tryb", "puste", "--id", "zle", "--tytul", "t", "--out", str(self.root / "p"))
            with self.assertRaises(SystemExit):
                self._export("--tryb", "puste", "--id", "B01", "--tytul", "t", "--out", str(out))


if __name__ == "__main__":
    unittest.main()


class OlderPackagePriorityTests(unittest.TestCase):
    """E-111: replay after an index update must keep later AI corrections."""

    def test_keep_fresher_existing_only_protects_translator_from_translator(self) -> None:
        sha = "a" * 64
        translator = {"pl": "Tłumacz", "en_sha256": sha}
        ai = {"pl": "AI", "en_sha256": sha, "origin": import_zwrotki.ORIGIN_AI}
        keep = import_zwrotki.keep_fresher_existing
        # Newer Translator entry is not overwritten by an older Translator package.
        self.assertTrue(keep(translator, sha, import_zwrotki.ORIGIN_TRANSLATOR))
        # ...but only when it was written at the current EN reference.
        self.assertFalse(keep(translator, "b" * 64, import_zwrotki.ORIGIN_TRANSLATOR))
        # A later AI correction (both packages older than the index) still wins.
        self.assertFalse(keep(ai, sha, import_zwrotki.ORIGIN_AI))
        # A Translator package always replaces an AI entry.
        self.assertFalse(keep(ai, sha, import_zwrotki.ORIGIN_TRANSLATOR))
        self.assertFalse(keep(None, sha, import_zwrotki.ORIGIN_TRANSLATOR))
