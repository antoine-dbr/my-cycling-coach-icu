"""Verify workout timing and distribution of the bundled Markdown resources."""
from pathlib import Path
import re
import tempfile
import unittest
from zipfile import ZipFile
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from build import build
from workouts import validate_workouts

SKILL = ROOT / 'plugins/my-cycling-coach-icu/skills/cycling-coach'


class WorkoutLibraryTests(unittest.TestCase):
    def test_malformed_cards_cannot_be_silently_skipped(self):
        text = (SKILL / 'assets/workout-library.md').read_text()
        for before, after, error in (
            ('Total: 30 min', '', 'missing/invalid planned total'),
            ('Total: 30 min', 'Total: 30 min\nTotal: 30 min', 'duplicate planned total'),
            ('## rec-45', '## rec-30', 'duplicate workout ID'),
            ('2. 15 min — Continuous easy', '2. 15 min — Warm up easy', 'duplicate warmup'),
            ('2 × 3 min', '0 × 3 min', 'must be positive'),
        ):
            self.assertIn(before, text)
            with self.subTest(change=after), self.assertRaisesRegex(ValueError, error):
                validate_workouts(text.replace(before, after, 1))

    def test_card_totals_and_repetition_arithmetic(self):
        text = (SKILL / 'assets/workout-library.md').read_text()
        self.assertEqual(len(validate_workouts(text)), 21)
        cards = [s for s in text.split('\n## ') if re.search(r'^Total: ', s, re.M)]
        self.assertEqual(len(cards), 21)
        ids = [c.splitlines()[0] for c in cards]
        self.assertEqual(len(set(ids)), 21)
        for card in cards:
            with self.subTest(card=card.splitlines()[0]):
                total = int(re.search(r'^Total: (\d+) min$', card, re.M)[1])
                self.assertTrue(30 <= total <= 120)
                steps = re.findall(r'^\d+\. (\d+) min(?: (\d+) sec)? — (.+)$', card, re.M)
                self.assertGreaterEqual(len(steps), 3)
                self.assertEqual(sum(int(m)*60+int(s or 0) for m,s,_ in steps), total*60)
                for m,s,body in steps:
                    terms = re.findall(r'(\d+) × (\d+) (min|sec)', body)
                    if terms:
                        self.assertEqual(sum(int(n)*int(t)*(60 if unit=='min' else 1) for n,t,unit in terms), int(m)*60+int(s or 0))
                for field in ('Purpose:', 'Easier:', 'Progression:', 'Suitability:'):
                    self.assertIn(field, card)
        for category in ('Recovery','Endurance','Tempo','Sweet spot','Threshold','VO2 max','Sprints'):
            self.assertEqual(len(re.findall(r'\*\* — '+category+r'\n',text)), 3)
        long_card = next(card for card in cards if card.startswith('end-long\n'))
        variant = re.search(r'For the (\d+)-minute variant, make this step (\d+) min', long_card)
        self.assertIsNotNone(variant)
        base_steps = re.findall(r'^\d+\. (\d+) min — (.+)$', long_card, re.M)
        variant_minutes = sum(
            int(variant[2]) if 'make this step' in description else int(minutes)
            for minutes, description in base_steps
        )
        self.assertEqual(variant_minutes, int(variant[1]))
        self.assertEqual(variant_minutes, 120)

    def test_distribution_includes_library_and_selection_rules(self):
        with tempfile.TemporaryDirectory() as dest:
            archive = build(output=Path(dest))
            with ZipFile(archive) as bundle:
                for rel in ('assets/workout-library.md','references/workout-selection.md',
                            'references/outdoor-workouts.md'):
                    self.assertEqual(bundle.read('skills/cycling-coach/'+rel), (SKILL/rel).read_bytes())

    def test_rejects_invalid_warmup_and_cooldown(self):
        text = (SKILL / 'assets/workout-library.md').read_text()
        for before, after, error in (
            ('1. 10 min — Warm up', '1. 5 min — Warm up', 'warmup must'),
            ('1. 15 min — Warm up', '1. 10 min — Warm up', 'warmup must'),
            ('5 min — Cool down', '10 min — Cool down', 'cooldown must'),
        ):
            with self.subTest(change=after), self.assertRaisesRegex(ValueError, error):
                validate_workouts(text.replace(before, after, 1))

    def test_rejects_bad_recovery_arithmetic_and_variant(self):
        text = (SKILL / 'assets/workout-library.md').read_text()
        for before, after, error in (
            ('2 × 3 min', '3 × 3 min', 'repetition/recovery sum'),
            ('make this step 105 min', 'make this step 110 min', 'variant duration sum'),
        ):
            with self.subTest(change=after), self.assertRaisesRegex(ValueError, error):
                validate_workouts(text.replace(before, after, 1))

    def test_build_rejects_invalid_timing(self):
        import shutil
        with tempfile.TemporaryDirectory() as dest:
            root = Path(dest) / 'repo'
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns('.git','dist','__pycache__','results'))
            library = root / SKILL.relative_to(ROOT) / 'assets/workout-library.md'
            library.write_text(library.read_text().replace('1. 15 min — Warm up', '1. 10 min — Warm up', 1))
            with self.assertRaisesRegex(ValueError, 'warmup must'):
                build(root)

    def test_outdoor_example_keeps_work_timed_and_recoveries_open(self):
        guide = (SKILL / 'references/outdoor-workouts.md').read_text()
        example = re.search(r'```text\n(.+?)\n```', guide, re.S)[1]
        steps = example.splitlines()
        self.assertEqual(len(steps), 7)
        self.assertEqual([bool(re.search('Press lap', step)) for step in steps],
                         [True, False, True, False, True, False, True])
        durations = [int(re.search(r'(\d+)m ',step)[1]) for step in steps]
        self.assertEqual(durations, [15, 6, 3, 6, 3, 6, 5])
        self.assertEqual(sum(durations), 44)


if __name__ == '__main__':
    unittest.main()
