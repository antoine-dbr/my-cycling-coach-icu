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
