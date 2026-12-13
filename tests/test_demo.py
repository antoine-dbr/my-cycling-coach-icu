"""Regression checks for the offline rider records and distributable demo."""
import unittest

from tools.check_sources import sources
from tools.export_demo import instructions, records, render
from tools.export_engine import ROOT, notes


class Demo(unittest.TestCase):
    def test_page_matches_release(self):
        page = (ROOT / "demo.html").read_text(encoding="utf-8")
        self.assertEqual(render(), page, "Run python3 -B tools/export_demo.py")
        self.assertIn("default-src 'none'", page)
        self.assertNotIn("https://", page)

    def test_simulation_excludes_answers_and_external_context(self):
        prefix = instructions(notes())
        for body in notes().values():
            self.assertEqual(prefix.count(body), 1)
        for case in records():
            prompt = prefix + case["facts"]
            self.assertIn("No tools", prompt)
            for key in ("reason", "next", "fail", "action"):
                self.assertNotIn(case[key], prompt)

    def test_matched_pair_changes_only_rest(self):
        longer, matched = records()[:2]
        self.assertEqual(longer["facts"].replace("6 min easy", "3 min easy"), matched["facts"])
        self.assertNotEqual(longer["facts"], matched["facts"])
        self.assertEqual([longer["decision"], matched["decision"]], ["Hold", "Build"])

    def test_decision_matrix_and_sources(self):
        ledger = list(sources())
        self.assertEqual(len(set(doi for _, _, doi in ledger)), 11)
        keys = {key for key, _, _ in ledger}
        cases = records()
        self.assertEqual(len(cases), 9)
        self.assertEqual({case["id"]: case["decision"] for case in cases}, {
            "cadence": "Hold", "matched": "Build", "fatigue": "Ease",
            "ftp": "Hold", "vo2": "Ease", "fade": "Hold", "time": "Hold",
            "race": "Hold", "conflict": "Ease",
        })
        for case in cases:
            self.assertTrue(all(case.values()))
            self.assertTrue(set(case["source"].split(" · ")[1].split(", ")) <= keys)

    def test_example_budgets(self):
        cases = {case["id"]: case for case in records()}
        for ftp in (220, 240):
            self.assertIn(str(round(ftp * .95)), cases["ftp"]["reason"])
        for reps, field in [(3, "reason"), (2, "next")]:
            elapsed = 2 + 12 + reps * 8 + (reps - 1) * 3 + 6
            self.assertIn(str(elapsed), cases["time"][field])
            self.assertEqual(elapsed <= 40, reps == 2)
