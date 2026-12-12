"""Release builder and workflow (D-17, E-124) — no game data, no network."""
from __future__ import annotations

from pathlib import Path
import re
import string
import unittest

from tools import build_release

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "release.yml"


def sample_coverage() -> dict:
    return {
        "wersja": "7-abcdef12",
        "commit": "abcdef1234567890",
        "steam_buildid": "27283367",
        "liscie": {"do_przekladu": 2000, "po_polsku": 1500, "tlumacz": 1000, "ai": 500, "po_angielsku": 500,
                   "procent_po_polsku": 75.0},
        "fabula": {"do_przekladu": 400, "tlumacz": 100},
        "zwrotki_tlumacza": ["LC_PL1", "LC_PL2", "LC_PL3"],
    }


class ReleaseNotesTests(unittest.TestCase):
    def test_template_has_only_known_placeholders(self) -> None:
        template = build_release.NOTES_TEMPLATE.read_text(encoding="utf-8")
        names = {m.group("named") or m.group("braced") for m in string.Template.pattern.finditer(template)
                 if m.group("named") or m.group("braced")}
        notes = build_release.render_notes(sample_coverage(), "P.zip", "C.zip", [])
        self.assertTrue(names)
        self.assertNotRegex(notes, r"\$[a-z_]+")

    def test_notes_state_the_owner_requirements(self) -> None:
        """Owner (E-124): ongoing translation, Translator supported by AI, from Korean not English."""
        notes = build_release.render_notes(sample_coverage(), "P.zip", "C.zip", [])
        self.assertIn("Tłumaczenie jest w toku", notes)
        self.assertIn("wyspecjalizowany Tłumacz", notes)
        self.assertIn("tłumaczenie AI", notes)
        self.assertIn("z koreańskiego, nie z angielskiego", notes)
        self.assertIn("niepowiązany z Project Moon", notes)
        self.assertIn("Select Custom Language", notes)

    def test_notes_numbers_and_files(self) -> None:
        notes = build_release.render_notes(sample_coverage(), "LCB_PL.zip", "LCB_Cz.zip", ["E-200: zmiana"])
        self.assertIn("**75,00%** (1\u00a0500 / 2\u00a0000)", notes)
        self.assertIn("50,00% (1\u00a0000)", notes)
        self.assertIn("**25,00%** (100 / 400 wpisów)", notes)
        self.assertIn("`LC_PL1`–`LC_PL3` (3)", notes)
        self.assertIn("`LCB_PL.zip`", notes)
        self.assertIn("`LCB_Cz.zip`", notes)
        self.assertIn("- E-200: zmiana", notes)
        self.assertNotIn("Pierwsze wydanie", notes)
        first = build_release.render_notes(sample_coverage(), "a", "b", [])
        self.assertIn("Pierwsze wydanie", first)

    def test_translator_packages_from_register(self) -> None:
        packages = build_release.translator_packages()
        self.assertIn("LC_PL1", packages)
        self.assertTrue(all(p.startswith("LC_PL") for p in packages))

    def test_changes_without_previous_release(self) -> None:
        self.assertEqual(build_release.changes_since(None), [])


class ReleaseWorkflowTests(unittest.TestCase):
    def setUp(self) -> None:
        self.text = WORKFLOW.read_text(encoding="utf-8")

    def test_triggers(self) -> None:
        on = self.text.split("\non:\n", 1)[1].split("\npermissions:", 1)[0]
        self.assertRegex(on, r"push:\n\s+branches: \[main\]")
        self.assertRegex(on, r"pull_request:\n\s+branches: \[main\]")
        self.assertIn("workflow_dispatch:", on)

    def test_publish_only_on_main_push_or_dispatch(self) -> None:
        publish = self.text.split("\n  publish:\n", 1)[1]
        self.assertIn("if: github.ref == 'refs/heads/main' && (github.event_name == 'push' || "
                      "github.event_name == 'workflow_dispatch')", publish)
        self.assertIn("contents: write", publish)
        self.assertIn("contents: read", self.text.split("\njobs:", 1)[0])

    def test_checkout_before_artifact_download(self) -> None:
        """mtgcrawler run 448: checkout after download wipes the downloaded release files."""
        publish = self.text.split("\n  publish:\n", 1)[1]
        self.assertLess(publish.index("actions/checkout@"), publish.index("actions/download-artifact@"))

    def test_latest_only_when_main_unchanged(self) -> None:
        self.assertIn('repos/${GH_REPO}/commits/main" --jq .sha)" = "$GITHUB_SHA"', self.text)
        self.assertIn('--draft=false --latest="$LATEST"', self.text)
        self.assertRegex(self.text, r"gh release create \"\$TAG\" --draft --target \"\$GITHUB_SHA\"")

    def test_uses_release_builder_with_checks(self) -> None:
        self.assertIn('VERSION="${GITHUB_RUN_NUMBER}-${GITHUB_SHA:0:8}"', self.text)
        self.assertIn("python tools/build_release.py", self.text)
        self.assertIn("--sprawdz-czytanki", self.text)
        self.assertGreaterEqual(len(re.findall(r"sha256sum --check SHA256SUMS.txt", self.text)), 2)


if __name__ == "__main__":
    unittest.main()
