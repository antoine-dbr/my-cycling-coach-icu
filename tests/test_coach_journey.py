"""Keep rehearsal packets reproducible, scoped and separate from their rubric."""
import unittest

from coach_journey import CASES, packet
from tools.export_engine import notes, skill_text, validate


class CoachJourney(unittest.TestCase):
    def test_install_packets_use_the_identical_public_loader(self):
        start = packet("install").split("\n\n" + CASES["install"])[0]
        failed = packet("install-failed").split("\n\n" + CASES["install-failed"])[0]
        self.assertEqual(start, failed)
        self.assertEqual(start.count("raw.githubusercontent.com"), 1)

    def test_other_packets_contain_working_sources_and_one_scenario(self):
        working = skill_text(notes())
        for case, scenario in CASES.items():
            if case.startswith("install"):
                continue
            with self.subTest(case=case):
                self.assertTrue(packet(case).endswith(working + "\n" + scenario))
                self.assertNotIn("Passing behavior", packet(case))
        self.assertTrue(working.endswith("End cycling-coach " + validate(notes()) + "\n"))
