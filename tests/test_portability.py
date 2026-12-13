"""Validate shipped notes and offline inputs without an assistant or network."""
from html import unescape
import re
import unittest

from fixtures import CASES, SEASONS, load_case
from rehearsal import JOURNAL_LIMIT, check_brief, check_journal
from replay import BRIEF, ROOT, packet
from tools.export_engine import plain_text, update_page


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
        for filename in ("engine.txt", "weekly-automation.md"):
            self.assertIn(f"{JOURNAL_LIMIT:,} characters", (ROOT / filename).read_text(encoding="utf-8"))

    def test_offline_copy_page(self):
        page = (ROOT / "copy-engine.html").read_text(encoding="utf-8")
        body = (ROOT / "engine.txt").read_text(encoding="utf-8")
        fields = re.findall(r"<textarea[^>]*>(.*?)</textarea>", page, re.S)
        self.assertEqual([unescape(field) for field in fields], [body])
        self.assertIn(f"{len(body)} characters", page)
        revised = "Cycling coach engine v99.1\n\nRide < 60 minutes & recover.\n"
        updated = update_page(page, revised)
        self.assertIn("My Cycling Coach · v99.1", updated)
        self.assertIn("Ride &lt; 60 minutes &amp; recover.", updated)
        self.assertEqual(update_page(updated, body), page)

    def test_paste_ready_engine(self):
        source = (ROOT / "engine.md").read_text(encoding="utf-8")
        body = (ROOT / "engine.txt").read_text(encoding="utf-8")
        self.assertEqual(body, plain_text(source), "Run python3 tools/export_engine.py")
        self.assertLessEqual(len(body), 5999)
        self.assertRegex(body, r"^Cycling coach engine v\d+\.\d+\n")
        self.assertNotRegex(body, r"(?m)^\s*(?:#|`{3}|[-*] )|\*\*|\]\(")
        for original, exported in zip(source.splitlines(), body.splitlines(), strict=True):
            if original != exported:
                self.assertIn(original, ("# " + exported, "## " + exported))

    def test_example_library(self):
        index = (ROOT / "examples/README.md").read_text(encoding="utf-8")
        entries = re.findall(r"^\| (.+?) \| \[.+?\]\((.+?)\) \|", index, re.M)
        notes = {"Cycling coach engine": (ROOT / "engine.md").read_text(encoding="utf-8")}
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
                if name not in ("Cycling coaching brief", "Cycling coach engine"):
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
            self.assertNotIn("github.com", blocks[0])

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
