"""Check the public example's structure. Human review is still required."""
from pathlib import Path
import re
import unittest

from rehearsal import check_brief


EXAMPLE = Path(__file__).resolve().parents[1] / "examples/shareable"
RULES = {"brief.md", "check-ins.md", "strength.md", "workouts.md", "post-ride.md"}
PROFILE = "athlete-profile.synthetic.md"


class SharedExample(unittest.TestCase):
    def test_profile_swap_does_not_leave_identifying_values_in_rules(self):
        rules = "\n".join((EXAMPLE / path).read_text(encoding="utf-8") for path in RULES)
        lines = (EXAMPLE / PROFILE).read_text(encoding="utf-8").splitlines()
        values = dict(line.split(" = ", 1) for line in lines)
        for key in ("club", "region", "sensor_map", "bike_roles", "interval_limits"):
            self.assertNotIn(values[key].casefold(), rules.casefold())
        self.assertNotRegex(rules, r"(?i)https?://|\S+@\S+|\b\d{4}-\d\d-\d\d\b")

    def test_only_the_synthetic_profile_is_included(self):
        self.assertEqual({p.name for p in EXAMPLE.iterdir()}, RULES | {PROFILE, "README.md"})
        lines = (EXAMPLE / PROFILE).read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "mode = synthetic")
        values = {}
        for line in lines[1:]:
            key, value = line.split(" = ", 1)
            self.assertRegex(key, r"^[a-z_]+$")
            self.assertNotIn(key, values)
            self.assertNotEqual(key, "mode")
            self.assertTrue(value.strip())
            values[key] = value

        required = set()
        for path in RULES:
            text = (EXAMPLE / path).read_text(encoding="utf-8")
            required.update(re.findall(r"\{\{([a-z_]+)\}\}", text))
            resolved = re.sub(r"\{\{([a-z_]+)\}\}", lambda m: values[m[1]], text)
            self.assertNotRegex(resolved, r"[{}]")
            if path == "brief.md":
                check_brief(text)
                self.assertIn(values["club"], resolved)
                self.assertNotIn(values["club"], text)
        self.assertEqual(required, set(values))
        for path in RULES | {PROFILE}:
            self.assertLessEqual(len((EXAMPLE / path).read_text(encoding="utf-8")), 5999)
