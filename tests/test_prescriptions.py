"""Deterministic checks of synthetic prescriptions, not simulated model results."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from prescriptions import validate_prescription

FIXTURE = json.loads((Path(__file__).parent / 'fixtures/prescriptions.json').read_text())


def draft_for(case):
    draft = {key: deepcopy(FIXTURE[key]) for key in ('workout', 'preferences')}
    for change in case['changes']:
        target = draft
        for key in change['path'][:-1]:
            target = target[int(key)] if isinstance(target, list) else target[key]
        key = change['path'][-1]
        target[int(key) if isinstance(target, list) else key] = deepcopy(change['value'])
    return draft


class PrescriptionTests(unittest.TestCase):
    def test_cli_accepts_valid_and_rejects_invalid_generated_draft(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'draft.json'
            for case, exit_code in ((FIXTURE['cases'][0], 0), (FIXTURE['cases'][1], 1)):
                path.write_text(json.dumps(draft_for(case)))
                result = subprocess.run([sys.executable, str(ROOT/'scripts/prescriptions.py'), str(path)],
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode, exit_code, result.stderr)

    def test_five_minute_limit_boundary_for_every_effort(self):
        for seconds in (1, 8, 30, 120, 250, 299, 300, 301, 360, 600):
            for index in (1, 3, 5):
                with self.subTest(seconds=seconds, index=index):
                    draft = draft_for(FIXTURE['cases'][0])
                    draft['workout']['steps'][index]['seconds'] = seconds
                    draft['workout']['planned_seconds'] += seconds - 300
                    draft['preferences']['time_budget_seconds'] = 10000
                    if seconds <= 300:
                        validate_prescription(**draft)
                    else:
                        with self.assertRaisesRegex(ValueError, 'exceeds outdoor stretch'):
                            validate_prescription(**draft)

    def test_non_finite_power_rejected(self):
        for value in (float('nan'), float('inf')):
            draft = draft_for(FIXTURE['cases'][0])
            draft['workout']['steps'][1]['power_pct'] = [value, value]
            with self.assertRaisesRegex(ValueError, 'invalid power target'):
                validate_prescription(**draft)


def make_test(case):
    def test(self):
        draft = draft_for(case)
        if case['error']:
            with self.assertRaisesRegex(ValueError, case['error']):
                validate_prescription(**draft)
        else:
            validate_prescription(**draft)
    return test


for case in FIXTURE['cases']:
    setattr(PrescriptionTests, 'test_' + case['name'], make_test(case))

if __name__ == '__main__':
    unittest.main()
