"""Check the published examples, not the full Intervals.icu workout grammar."""
from pathlib import Path
import re
import unittest


WORKOUTS = (Path(__file__).resolve().parents[1] / "examples/workouts.md").read_text(
    encoding="utf-8"
)


def seconds(step):
    duration = re.search(r"\b(?:(\d+)m(?:(\d+)s)?|(\d+)s)\b", step)
    if not duration:
        raise ValueError(f"Missing duration in {step}")
    minutes, seconds, standalone = duration.groups()
    return 60 * int(minutes or 0) + int(seconds or standalone or 0)


class WorkoutExamples(unittest.TestCase):
    def test_session_budgets(self):
        rows = re.findall(r"^\| (.+?) \| (\d+) min \| (\d+) min.*$", WORKOUTS, re.M)
        blocks = re.findall(r"`{3}text\n(.*?)\n`{3}", WORKOUTS, re.S)
        self.assertEqual(len(rows), 6)
        self.assertEqual(len(blocks), len(rows) + 1)
        for (name, work, total), block in zip(rows, blocks):
            with self.subTest(name=name):
                steps = block.splitlines()
                self.assertEqual(sum(map(seconds, steps)), int(total) * 60)
                outdoor = name.startswith("Outdoor")
                if not outdoor:
                    self.assertEqual(steps[0], "- Warmup 15m")
                groups = re.split(r"^- Recovery .*$", block, flags=re.M)
                count, minutes = map(int, name.split()[-1].split("×"))
                self.assertEqual(len(groups), count)
                for group in groups:
                    main = [s for s in group.splitlines() if s and
                            not s.startswith(("- Warmup", "- Cooldown"))]
                    self.assertEqual(sum(map(seconds, main)), 60 * minutes)
                    if outdoor:
                        self.assertLessEqual(60 * minutes, 250)
                    if "Over-Unders" in name:
                        self.assertEqual(main, ["- Under 2m 95%", "- Over 1m 105%"] * (minutes // 3))
                self.assertEqual(count * minutes, int(work))
                if outdoor:
                    for step in steps:
                        if step.startswith("- Recovery"):
                            self.assertGreaterEqual(seconds(step), 240)

    def test_optional_warmup_replaces_free_ride(self):
        steps = WORKOUTS.split("## Alternative warm-up")[1].split("```text\n")[1]
        steps = steps.split("\n```")[0].splitlines()
        self.assertEqual(sum(map(seconds, steps)), 15 * 60)
        self.assertRegex(steps[0], r" ramp \d+-\d+%$")
        self.assertEqual([seconds(s) for s in steps if s.endswith("115%")], [30, 60])
