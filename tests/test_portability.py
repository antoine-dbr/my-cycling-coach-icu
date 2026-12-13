"""Validate shipped notes and offline inputs without an assistant or network."""
import re
import unittest

from fixtures import CASES, SEASONS, load_case
from rehearsal import JOURNAL_LIMIT, check_brief, check_journal
from replay import BRIEF, ROOT, packet
from tools.export_engine import SKILL, notes as shared_notes, skill_text, validate


class Portability(unittest.TestCase):
    def test_journal_body_includes_whitespace_and_counts_characters(self):
        body = "é" * 1998 + " \n"
        self.assertEqual(check_journal(body), {"characters": 2000, "remaining": 0})
        with self.assertRaisesRegex(ValueError, "exceeds 2,000 characters by 1"):
            check_journal(body + "\n")
        with self.assertRaises(ValueError):
            check_journal(" \n")

    def test_journal_example_fits_the_published_limit(self):
        example = (ROOT / "examples/coaching-journal.md").read_text(encoding="utf-8")
        sample = example.split("## How a new chat", 1)[0]
        body = "\n".join(line[1:].lstrip() for line in sample.splitlines() if line.startswith(">"))
        check_journal(body)
        for filename in (SKILL, "weekly-automation.md"):
            self.assertIn(f"{JOURNAL_LIMIT:,} characters", (ROOT / filename).read_text(encoding="utf-8"))

    def test_skill_contains_only_release_sources(self):
        bundle = shared_notes()
        published = SKILL.read_bytes()
        self.assertEqual(published, skill_text(bundle).encode())
        self.assertTrue(published.startswith(b"---\nname: cycling-coach\n"))
        self.assertIn(published.decode(), packet("race"))
        self.assertNotIn(b"https://", published)

    def test_skill_is_not_a_library_note(self):
        bundle = shared_notes()
        bundle["Cycling coach engine"] += "x" * 6000
        self.assertIn("x" * 6000, skill_text(bundle))

    def test_release_is_atomic(self):
        bundle = shared_notes()
        version = validate(bundle)
        for name, body in bundle.items():
            for bad in ("", body.replace(version, "v0.0", 1), body.splitlines()[0] + "\n"):
                with self.assertRaises(ValueError):
                    validate({**bundle, name: bad})
            with self.assertRaises(ValueError):
                validate({k: v for k, v in bundle.items() if k != name})
            self.assertIn(name, packet("baseline"))
            self.assertIn(body, packet("race"))

    def test_example_library(self):
        index = (ROOT / "examples/README.md").read_text(encoding="utf-8")
        entries = re.findall(r"^\| (.+?) \| \[.+?\]\((.+?)\) \|", index, re.M)
        notes = {}
        for name, path in entries:
            self.assertNotIn(name, notes)
            notes[name] = (ROOT / "examples" / path).read_text(encoding="utf-8")
        self.assertLessEqual(len(notes), 10)
        core = notes["Cycling coaching brief"]
        check_brief(core)
        for name, body in notes.items():
            with self.subTest(note=name):
                self.assertTrue(body.strip())
                self.assertLessEqual(len(body), 5999)
                self.assertNotIn(".md", body)
                if name != "Cycling coaching brief":
                    self.assertIn(name, core)
        for target in re.findall(r"^.*?\bRead (.*?) for ", core, re.M):
            self.assertIn(target, notes)

    def test_scheduled_entry_points(self):
        engine = (ROOT / "engine.md").read_text(encoding="utf-8")
        self.assertRegex(engine, r"^# Cycling coach engine v\d+\.\d+\n")
        for name in ["daily-automation.md", "weekly-automation.md"]:
            text = (ROOT / name).read_text(encoding="utf-8")
            blocks = re.findall(r"```text\n(.*?)\n```", text, re.S)
            self.assertEqual(len(blocks), 1)
            self.assertIn("Cycling coach engine", blocks[0])
            self.assertIn("read-only", blocks[0])
            self.assertIn("raw.githubusercontent.com", blocks[0])
            self.assertNotIn("raw.githubusercontent.com", packet("race"))

    def test_fresh_chat_has_no_previous_telemetry(self):
        check_brief(BRIEF)
        handoff = "Jan 13 · Compare the last climb after short rests."
        followup = packet("longer-rest", handoff)
        self.assertIn(handoff, followup)
        self.assertNotIn("88/82/75", followup)
        self.assertNotIn(handoff, packet("longer-rest"))
        self.assertIn("88/82/75", packet("baseline"))

    def test_original_week_fixtures(self):
        for season in SEASONS:
            for case in CASES:
                with self.subTest(season=season, case=case):
                    load_case(season, case)
