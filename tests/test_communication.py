"""Check fictional review packets and keep the reviewer rubric out of prompts."""
import unittest
from communication import CASES, packet
from tools.export_engine import notes, skill_text


class Communication(unittest.TestCase):
    def test_cases_are_isolated_and_include_complete_working_skill(self):
        skill = skill_text(notes())
        for name, facts in CASES.items():
            with self.subTest(case=name):
                prompt = packet(name)
                self.assertEqual(prompt.count(skill), 1)
                self.assertIn(facts, prompt)
                self.assertIn('No tools, live integrations, writes', prompt)
                self.assertNotIn('What to look for', prompt)
                self.assertNotIn('Fail if', prompt)
                for other, other_facts in CASES.items():
                    if other != name:
                        self.assertNotIn(other_facts, prompt)


    def test_packaged_zone_chart_preserves_values_and_range_semantics(self):
        skill = skill_text(notes())
        style = skill.split("## Communicate like a coach", 1)[1].split("## Start each review", 1)[0]
        for rule in ("labeled bar chart", "supported display in the first reply", "exact durations",
                     "overlapping ranges such as sweet spot separately", "never stack or add",
                     "Don’t infer overlap duration", "line chart for trends", "label dates and units", "table for exact lookups",
                     "short sentence for a single number", "visual preferences", "compact table"):
            self.assertIn(rule, style)


    def test_packaged_rpe_dialog_preserves_submission_and_eligibility(self):
        skill = skill_text(notes())
        review = skill.split("## On-demand check-ins and Sunday digests", 1)[1]
        for rule in ("verified completed activities", "accessible, blank rating",
                     "same reply", "can return a submission to chat",
                     "1–10 integer slider (step 1, selected number visible",
                     "its own Skip", "Submit rating", "untouched defaults",
                     "rider actively chooses or confirms", "even for identical names",
                     "rider opt-outs", "immediately ask for the same 1–10",
                     "without opening a redundant dialog", "reread its activity by ID",
                     "A rating is not calendar approval"):
            with self.subTest(rule=rule):
                self.assertIn(rule, review)
