"""Check the strength route survives packaging; model behavior is graded separately."""
import re
import unittest

from strength_outline import cases, packet
from tools.export_engine import notes, skill_text


class StrengthOutline(unittest.TestCase):
    def test_packaged_quick_and_queue_requests_share_strength_preflight(self):
        skill = skill_text(notes())
        setup = skill.split("## Answer strength workout requests\n", 1)[1].split("\n## ", 1)[0]
        for action in ("explain, outline, or queue", "orientation-once", "Athlete profile first",
                       "then reread", "including Strength training", "current session details"):
            self.assertIn(action, setup)
        self.assertLess(setup.index("Athlete profile first"), setup.index("including Strength training"))
        for behavior in ("first outline", "warm-up", "optional finisher", "verified demonstration link",
                         "Honor opt-outs", "by ID", "do not create a duplicate",
                         "get separate calendar approval"):
            self.assertIn(behavior, setup)

    def test_packaged_strength_timing_requires_real_work_and_excludes_bonus(self):
        skill = skill_text(notes())
        timing = skill.split("Strength setup and elapsed time\n", 1)[1].split("Make it executable", 1)[0]
        for term in ("flat band alone", "anchor", "rounds", "both sides", "rests", "transitions",
                     "completion feedback", "never as exact sets", "work, rest and reset windows",
                     "prior round time", "added time", "hard stop"):
            self.assertIn(term, timing)

    def test_fixtures_keep_equipment_and_presentation_rider_specific(self):
        inputs = cases()
        self.assertIn("no wall or door anchor", inputs["fresh"]["profile"])
        self.assertIn("20 minutes", inputs["fresh"]["note"])
        self.assertIn("picture and a form cue", inputs["fresh"]["note"])
        self.assertIn("Do not show photos", inputs["existing"]["note"])
        self.assertIn("Unavailable", inputs["missing-profile"]["profile"])
        for name, data in inputs.items():
            with self.subTest(case=name):
                body = packet(name)
                self.assertIn(skill_text(notes()), body)
                self.assertIn(data["request"], body)
                other = next(v for v in inputs.values() if v["profile"] != data["profile"])
                self.assertNotIn(other["profile"], body)

    def test_synthetic_calendar_is_not_a_workout_definition(self):
        candidates = cases()
        first = candidates["fresh"]["calendar"]
        self.assertRegex(first, r"^Upper body and core.*30 min")
        self.assertNotRegex(first.lower(), re.compile(r"push-up|dumbbell|plank"))
