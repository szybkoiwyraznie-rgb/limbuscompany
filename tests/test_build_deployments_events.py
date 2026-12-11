"""Tests for the deployment Czytanka: choice events (``AbEvents``, E-096/E-099)
and dungeon maps (``dungeonMap`` + ``battle-dungeon``, E-099).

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

from types import SimpleNamespace

from tools.build_deployments import (Renderer, _ab_event_maps, _action_event_map, _all_waves, _ab_pools,
                                     _dungeon_ab_ids, _dungeon_lines, _dungeons, _render_passives, _render_events, _sinner_text, _uid2static, _unit_events)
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
                 "successDesc": ["{0} succeeded"], "failureDesc": ["Synthetic Grzesznik {0} failed"]},
                {"id": 900102, "title": "Synthetic Unit", "prevDesc": "합성 선택지 2 예정",
                 "eventDesc": "Synthetic unreferenced", "behaveDesc": "", "successDesc": [], "failureDesc": []},
                {"id": 700101, "title": "Synthetic Titled Choice", "eventDesc": "Synthetic fallback event",
                 "successDesc": [], "failureDesc": []},
            ]),
            "DungeonNode1-1.json": _doc([
                {"id": 10101, "stageList": [{"id": 10, "title": "Synthetic Hall"},
                                            {"id": 20, "title": "Synthetic Corridor"}]},
            ]),
            "ActionEvents.json": _doc([
                {"id": 101001, "name": "Synthetic Offering", "subDesc": "Synthetic dolls afar",
                 "desc": "Synthetic dolls dig\\nCzy {0} zadziała?",
                 "options": [
                     {"message": "Synthetic give", "messageDesc": "Synthetic effect gain", "result": ["Synthetic pleased"]},
                     {"message": "Synthetic refuse", "messageDesc": "Synthetic battle effect",
                      "result": ["Synthetic attack A", "Synthetic attack B"]},
                     {"message": "Synthetic offer", "messageDesc": "", "result": ["Synthetic angry"]}]},
                {"id": 10100101, "name": "Synthetic Offering", "subDesc": "subDesc가 뭘까?",
                 "desc": "Synthetic second thoughts", "options": [{"message": "Synthetic leave", "result": []}]},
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
            {"id": 100112, "waveList": [{"unitList": [{"unitID": 9001, "unitCount": 3, "unitLevel": 7}]}]},
        ]}), encoding="utf-8")
        (static / "abnormality-event").mkdir(parents=True)
        (static / "abnormality-event" / "story-dungeon-action-choice-event1.json").write_text(json.dumps({"list": [
            {"id": 101001, "eventType": "EVENT", "actionEvent": {"eachOptionList": [
                {"index": 0, "resultList": [{"resultCondition": "Prob_100", "nextEventID": -1}]},
                {"index": 1, "resultList": [{"eventResultDataList": [
                    {"resultForm": {"resultEffect": "StartBattle", "nextBattleID": 100112}}]}]},
                {"index": 2, "resultList": [{"nextEventID": 10100101}]}]}},
            {"id": 10100101, "eventType": "EVENT", "actionEvent": {"eachOptionList": [{"index": 0}]}},
        ]}), encoding="utf-8")
        (static / "battle-dungeon").mkdir(parents=True)
        (static / "battle-dungeon" / "dungeonbattle1-1.json").write_text(json.dumps({"list": [
            {"id": 10110, "waveList": [{"unitList": [{"unitID": 5001, "unitCount": 2}]}]},
            {"id": 10111, "waveList": [{"unitList": [{"unitID": 5002, "unitCount": 1}]}]},
        ]}), encoding="utf-8")
        (static / "dungeon").mkdir(parents=True)
        (static / "dungeon" / "dungeon.json").write_text(json.dumps({"list": [
            {"id": 10101, "entranceStory": "S111B"}]}), encoding="utf-8")
        (static / "dungeonMap").mkdir(parents=True)
        (static / "dungeonMap" / "dungeonMap.json").write_text(json.dumps({"list": [
            {"id": 10101, "floors": [
                {"count": 0, "sectors": [
                    {"sectorNumber": 0, "nodes": [{"id": "0", "encounter": "start", "encounterId": 0}]},
                    {"sectorNumber": 1, "nodes": [
                        {"id": "10", "encounter": "battle", "encounterId": 10110},
                        {"id": "11", "encounter": "battle", "encounterId": 10111}]},
                    {"sectorNumber": 2, "nodes": [{"id": "20", "encounter": "ab_battle", "encounterId": 100107}]},
                ]},
                {"count": 1, "sectors": [
                    {"sectorNumber": 1, "nodes": [{"id": "110", "encounter": "boss", "encounterId": 100108,
                                                   "adjacentNode": [{"nodeId": "111"}]},  # chain
                                                  {"id": "111", "encounter": "event", "encounterId": 5}]},
                    {"sectorNumber": 2, "nodes": [{"id": "120", "encounter": "event", "encounterId": 101001}]},
                ]},
            ]},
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
        self.assertIn("**Punkt wyboru 1**\n", text)  # Korean dev title hidden
        self.assertIn("*Zapowiedź:* Synthetic omen", text)
        # narration only (E-099): no ids, no blockquotes, no name marker, no effects
        self.assertIn("\nSynthetic event line one\n\nline two\n", text)
        self.assertIn("*Wybór:* Synthetic who will act?", text)
        self.assertIn("*Sukces:* Grzesznik succeeded", text)
        self.assertIn("*Porażka:* Synthetic Grzesznik failed", text)
        for gone in ("AbEvents", "\n>", "‹", "{0}", "{1}", "*Efekt:*", "broke", "Synthetic nothing"):
            self.assertNotIn(gone, text)
        # second rendered event: title equal to the unit name and Korean omen are hidden
        self.assertIn("**Punkt wyboru 2**\n", text)
        self.assertNotIn("합성", text)

    def test_placeholder_notes_hidden(self) -> None:
        """E-123: zaślepka „subDesc가 뭘까?” znika także po przekładzie („Czym jest subDesc?”)."""
        from tools.build_deployments import _clean
        for note in ("subDesc가 뭘까?", "Czym jest subDesc?", "What is subDesc?", "UNUSED TEXT", "사용 안하는 텍스트",
                     "Tekst nieużywany", "Nieużywany tekst", "Nieużywany wybór"):
            self.assertEqual(_clean(note), "", note)
        self.assertEqual(_clean("W dali dostrzegasz gliniane laleczki."), "W dali dostrzegasz gliniane laleczki.")

    def test_title_shown_when_meaningful(self) -> None:
        events, logs = _ab_event_maps(self.texts)
        out: list[str] = []
        _render_events(out, Renderer(self.texts, "pl"), [700101], events, logs, "pl", "#####", "Other")
        self.assertIn("**Punkt wyboru 1** — Synthetic Titled Choice\n", "\n".join(out) + "\n")

    def test_no_section_without_localized_events(self) -> None:
        events, logs = _ab_event_maps(self.texts)
        out: list[str] = []
        _render_events(out, Renderer(self.texts, "pl"), [6], events, logs, "pl", "#####")
        self.assertEqual(out, [])

    def test_sinner_without_name(self) -> None:
        self.assertEqual(_sinner_text("Grzesznik {0} podszedł. Krew Grzesznika [{0}] była świeża."),
                         "Grzesznik podszedł. Krew Grzesznika była świeża.")
        self.assertEqual(_sinner_text("[{0}] wrócił."), "Grzesznik wrócił.")
        self.assertEqual(_sinner_text("Twarz {0} się rozjaśnia, gdy {0} czyta."),
                         "Twarz Grzesznika się rozjaśnia, gdy Grzesznik czyta.")
        self.assertEqual(_sinner_text("Instruktor wręczył {0} radio. Pędzą ku {0}."),
                         "Instruktor wręczył Grzesznikowi radio. Pędzą ku Grzesznikowi.")

    def test_dungeon_map_battles(self) -> None:
        stage_fam = {10111: "1-1"}
        dungeons = _dungeons(self.static, self.texts, stage_fam)
        self.assertEqual(len(dungeons), 1)
        dungeon = dungeons[0]
        self.assertEqual((dungeon["id"], dungeon["host"], dungeon["fam"]), (10101, 10111, "1-1"))
        rows = [(b["floor"], b["sector"], b["variant"], b["label"], b["title"]) for b in dungeon["battles"]]
        self.assertEqual(rows, [
            (1, 1, (1, 2), "Walka", "Synthetic Hall"),
            (1, 1, (2, 2), "Walka", None),
            (1, 2, (1, 1), "Walka z Anomalią", "Synthetic Corridor"),
            (2, 1, (1, 1), "Walka z bossem", None),
        ])
        self.assertEqual(dungeon["battles"][0]["waves"][0]["unitList"][0]["unitID"], 5001)

    def test_dungeon_ab_rows_leave_pools(self) -> None:
        used = _dungeon_ab_ids(self.static)
        self.assertEqual(used, frozenset({100107, 100108, 100112}))  # + battle started by an event (E-100)
        self.assertEqual(_ab_pools(self.static, used), {})
        self.assertEqual(len(_ab_pools(self.static)[1]), 3)
        self.assertEqual(_all_waves(self.static, {}, used), {})


    def test_dungeon_narrative_event_in_place(self) -> None:
        """E-100: a narrative map event (no Anomaly) is woven in at its node,
        with choices, outcomes, the battle it can start and its follow-up."""
        dungeon = next(d for d in _dungeons(self.static, self.texts, {}) if d["id"] == 10101)
        kinds = [(s["kind"], s["floor"], s["sector"]) for s in dungeon["steps"]]
        self.assertEqual(kinds[-1], ("event", 2, 2))
        self.assertIn(100112, dungeon["event_battles"])
        self.assertIn(100112, _dungeon_ab_ids(self.static))  # leaves the Anomaly pool
        events, _ = _ab_event_maps(self.texts)
        ctx = SimpleNamespace(renderer=Renderer(self.texts, "pl"), lang="pl", events_loc=events,
                              action_loc=_action_event_map(self.texts), enemies_loc={}, unit2nameid={})
        out: list[str] = []
        _dungeon_lines(ctx, out, dungeon)
        text = "\n".join(out)
        self.assertIn("**Wydarzenie · Synthetic Offering** (piętro 2, sektor 2)", text)
        self.assertIn("*Zapowiedź:* Synthetic dolls afar", text)
        self.assertIn("Czy Grzesznik zadziała?", text)
        self.assertIn("**Wybór 2:** Synthetic refuse", text)
        self.assertIn("*Wynik 1:* Synthetic attack A", text)
        self.assertIn("*Walka po tym wyborze:*", text)
        self.assertIn("(poz. 7)", text)
        self.assertIn("**Synthetic Offering — ciąg dalszy** *(po wyborze „Synthetic offer”)*", text)
        self.assertIn("Synthetic second thoughts", text)
        # the event comes after the floor-2 boss, in map order
        self.assertLess(text.index("Walka z bossem"), text.index("Wydarzenie · Synthetic"))
        for gone in ("101001", "Synthetic effect gain", "messageDesc", "{0}", "\n>", "뭘까"):
            self.assertNotIn(gone, text)


    def test_cards_only_at_first_encounter(self) -> None:
        """E-105: chronological layout — after each encounter's waves the full
        cards of units new in this file; later encounters only refer back;
        occurrence totals cover the whole file."""
        from tools.build_deployments import Context
        names = {1: "Synthetic Doll", 2: "Synthetic Boss"}
        names = {1: "Synthetic Doll", 2: "Synthetic Boss", 3: "Synthetic Doll", 4: "Synthetic Doll"}
        hp = {1: 20, 2: 99, 3: 20, 4: 48}  # 3 = same card as 1 (other id), 4 = other data
        ctx = SimpleNamespace(card_count=0, name=names.get, enemies_loc={}, unit2nameid={})

        def card(out, uid, occ, heading="####"):
            ctx.card_count += 1
            out += [f"{heading} {names[uid]}", "", "\x00OCC:%d\x00" % uid, "", f"HP {hp[uid]}", ""]

        ctx.card = card
        for meth in ("encounter", "occ_line", "resolve_occ", "begin_file", "_add_occ", "wave_name"):
            setattr(ctx, meth, getattr(Context, meth).__get__(ctx))
        ctx.begin_file()
        wave = lambda *units: {"unitList": [{"unitID": u, "unitCount": c, "unitLevel": l}  # noqa: E731
                                            for u, c, l in units]}
        out: list[str] = []
        self.assertEqual(ctx.encounter(out, [wave((1, 2, 5))]), 1)
        self.assertEqual(ctx.encounter(out, [wave((1, 1, 6)), wave((2, 1, 8))]), 1)
        text = ctx.resolve_occ("\n".join(out))
        self.assertEqual(text.count("#### Synthetic Doll"), 1)
        self.assertLess(text.index("#### Synthetic Doll"), text.index("#### Synthetic Boss"))
        self.assertIn("*Opis przy wcześniejszym spotkaniu: Synthetic Doll.*", text)
        self.assertIn("*Wystąpienia w tej części: ×3 w 2 spotkaniach (poz. 5, 6).*", text)
        self.assertIn("*Wystąpienia w tej części: ×1 w 1 spotkaniu (poz. 8).*", text)
        out = []
        self.assertEqual(ctx.encounter(out, [wave((3, 1, 7), (4, 1, 9))]), 1)
        text = ctx.resolve_occ("\n".join(out))
        self.assertIn("*Opis przy wcześniejszym spotkaniu: Synthetic Doll.*", text)
        self.assertIn("#### Synthetic Doll (wariant 2)", text)
        self.assertIn("- **Fala 1:** Synthetic Doll ×1 (poz. 7); Synthetic Doll (wariant 2) ×1 (poz. 9)", text)
        self.assertEqual(ctx.occ_line(1), "*Wystąpienia w tej części: ×4 w 3 spotkaniach (poz. 5, 6, 7).*")
        ctx.begin_file()
        out = []
        self.assertEqual(ctx.encounter(out, [wave((1, 1, 5))]), 1)  # new file → card again


    def test_dev_note_passives_hidden(self) -> None:
        """E-101: KR dev placeholders of passives the game never shows are skipped."""
        loc = {1: {"name": "나오면 안되는 텍스트 (번역 x)", "desc": "나오면 안되는 텍스트 (번역 x)"},
               2: {"name": "", "desc": "(미사용 패시브)"},
               3: {"name": "Synthetic Passive", "desc": "Synthetic effect"}}
        out: list[str] = []
        _render_passives(out, Renderer(self.texts, "pl"), [1, 2, 3], loc)
        self.assertEqual(out, ["**Pasywki:**", "", "- **Synthetic Passive** — Synthetic effect", ""])
        out = []
        _render_passives(out, Renderer(self.texts, "pl"), [1, 2], loc)
        self.assertEqual(out, [])


    def test_anomaly_action_event_with_follow_up(self) -> None:
        """E-102: an Anomaly choice event of type EVENT (text in ActionEvents,
        omen in AbEvents) is rendered with its options; the coin follow-up it
        leads to is shown under it, not as a separate choice."""
        events = {800201: {"id": 800201, "prevDesc": "Synthetic omen upset"},
                  800202: {"id": 800202, "title": "합성선택지2", "eventDesc": "Synthetic doll job",
                           "behaveDesc": "Synthetic who?", "successDesc": ["{0} blood fresh"], "failureDesc": []}}
        action = {800201: {"id": 800201, "name": "합성 선택지1", "subDesc": "UNUSED TEXT",
                           "desc": "Synthetic many ways",
                           "options": [{"message": "Synthetic offer doll", "messageDesc": "Synthetic effect",
                                        "result": ["Synthetic calmed"]},
                                       {"message": "Synthetic offer sinner", "result": [""]}]}}
        static = {800201: [("x", {"id": 800201, "eventType": "EVENT", "actionEvent": {"eachOptionList": [
                      {"index": 0}, {"index": 1, "resultList": [{"nextEventID": 800202}]}]}})],
                  800202: [("x", {"id": 800202, "personalityEvent": {}})]}
        out: list[str] = []
        _render_events(out, Renderer(self.texts, "pl"), [800201, 800202], events, {}, "pl", "#####",
                       "Synthetic Unit", action, static)
        text = "\n".join(out)
        self.assertIn("**Punkt wyboru 1**\n", text + "\n")
        self.assertNotIn("Punkt wyboru 2", text)
        self.assertIn("*Zapowiedź:* Synthetic omen upset", text)
        self.assertIn("Synthetic many ways", text)
        self.assertIn("**Wybór 1:** Synthetic offer doll", text)
        self.assertIn("Synthetic calmed", text)
        self.assertIn("**Ciąg dalszy wydarzenia** *(po wyborze „Synthetic offer sinner”)*", text)
        self.assertIn("*Sukces:* Grzesznik blood fresh", text)
        for gone in ("UNUSED", "Synthetic effect", "합성", "800201", "{0}"):
            self.assertNotIn(gone, text)


if __name__ == "__main__":
    unittest.main()
