"""Offline handoff and write-preflight regressions; no live/model calls."""
from copy import deepcopy
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from checkins import ASSETS, prepare_rpe_update, render_handoff, verify_rpe_readback


class HandoffTests(unittest.TestCase):
    def test_default_is_daily_around_six_in_rider_timezone(self):
        result = render_handoff('America/New_York')
        self.assertIn('daily around 18:00 in America/New_York', result)
        self.assertIn('Timing mode: flexible_schedule\n', result)
        self.assertIn('RRULE:FREQ=DAILY;BYHOUR=18;BYMINUTE=0;BYSECOND=0', result)
        self.assertNotIn('[chosen', result)
        self.assertNotIn('[confirmed', result)
        self.assertNotIn('[Insert', result)

    def test_custom_exact_time_preserves_timezone_for_dst(self):
        result = render_handoff('Europe/Paris', '20:30', exact=True)
        self.assertIn('daily at 20:30 in Europe/Paris', result)
        self.assertIn('Timing mode: exact_schedule\n', result)
        self.assertIn('BYHOUR=20;BYMINUTE=30', result)
        self.assertNotIn('flexible_schedule', result)
        self.assertNotIn('DTSTART', result)  # no stale one-off date/fixed UTC offset

    def test_midnight_and_last_minute_are_valid(self):
        for time, rule in [('00:00', 'BYHOUR=0;BYMINUTE=0'),
                           ('23:59', 'BYHOUR=23;BYMINUTE=59')]:
            with self.subTest(time=time):
                self.assertIn(rule, render_handoff('Asia/Kolkata', time))

    def test_invalid_times_cannot_be_silently_defaulted(self):
        for time in ('24:00', '18:60', '6pm', '6:00', '', None, '18:00\nRRULE:FREQ=HOURLY'):
            with self.subTest(time=time), self.assertRaisesRegex(ValueError, 'HH:MM'):
                render_handoff('America/New_York', time)

    def test_unknown_timezone_cannot_be_replaced_by_host_timezone(self):
        for zone in ('', None, 'Invalid/Zone', '../zone', '/etc/passwd', 'UTC-05:00'):
            with self.subTest(zone=zone), self.assertRaisesRegex(ValueError, 'timezone'):
                render_handoff(zone)

    def test_full_recurring_body_is_embedded_once_without_setup_wrapper(self):
        result = render_handoff('America/New_York')
        body = (ROOT / ASSETS / 'daily-automation-prompt.md').read_text().partition('\n')[2].strip()
        self.assertEqual(result.count(body), 1)
        self.assertNotIn('Create or update one recurring automation', body)
        self.assertNotIn('Schedule rule:', body)
        self.assertIn('Keep my separate weekly review unchanged.', result)
        self.assertIn('update it rather than creating a duplicate', result)

    def test_missing_or_duplicate_template_marker_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / ASSETS, root / ASSETS)
            path = root / ASSETS / 'daily-automation-setup.md'
            original = path.read_text()
            for replacement in ('18:00', '[chosen local time] [chosen local time]'):
                path.write_text(original.replace('[chosen local time]', replacement))
                with self.assertRaisesRegex(ValueError, 'template marker'):
                    render_handoff('America/New_York', root=root)

    def test_empty_run_body_fails_instead_of_rendering_placeholder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / ASSETS, root / ASSETS)
            (root / ASSETS / 'daily-automation-prompt.md').write_text('# Heading only\n')
            with self.assertRaisesRegex(ValueError, 'recurring instructions'):
                render_handoff('America/New_York', root=root)

    def test_cli_renders_valid_handoff_and_rejects_missing_timezone(self):
        command = [sys.executable, str(ROOT / 'scripts/checkins.py')]
        result = subprocess.run(command + ['--timezone', 'Europe/Paris', '--time', '20:30', '--exact'],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('daily at 20:30 in Europe/Paris', result.stdout)
        missing = subprocess.run(command, text=True, capture_output=True)
        self.assertNotEqual(missing.returncode, 0)
        self.assertEqual(missing.stdout, '')


class RpePreflightTests(unittest.TestCase):
    def setUp(self):
        self.records = [
            {'id': 'synthetic-a', 'name': 'Ride', 'rpe': None, 'feel': 2, 'description': 'Keep me'},
            {'id': 'synthetic-b', 'name': 'Ride', 'rpe': 4, 'feel': 3},
        ]

    def test_every_native_grade_is_preserved_without_conversion(self):
        for score in range(1, 11):
            with self.subTest(score=score):
                draft = prepare_rpe_update('synthetic-a', score, self.records)
                self.assertEqual(draft, {'activity_id': 'synthetic-a', 'rpe': score})

    def test_valid_numeric_rating_is_not_rounded(self):
        self.assertEqual(prepare_rpe_update('synthetic-a', 7.5, self.records)['rpe'], 7.5)

    def test_invalid_rating_is_not_clamped_or_coerced(self):
        for score in (0, -1, 11, 0.99, 10.01, 10**1000, True, False, None, '7',
                      float('nan'), float('inf'), float('-inf')):
            with self.subTest(score=score), self.assertRaisesRegex(ValueError, 'RPE'):
                prepare_rpe_update('synthetic-a', score, self.records)

    def test_duplicate_titles_resolve_only_by_id(self):
        self.assertEqual(prepare_rpe_update('synthetic-a', 7, self.records)['activity_id'], 'synthetic-a')
        for identity in ('Ride', 'unknown', '', None):
            with self.subTest(identity=identity), self.assertRaises(ValueError):
                prepare_rpe_update(identity, 7, self.records)

    def test_duplicate_ids_are_ambiguous(self):
        with self.assertRaisesRegex(ValueError, 'uniquely'):
            prepare_rpe_update('synthetic-a', 7, self.records + [deepcopy(self.records[0])])

    def test_existing_equal_rating_is_noop(self):
        self.assertIsNone(prepare_rpe_update('synthetic-b', 4, self.records))

    def test_conflicting_or_malformed_existing_rating_requires_reconciliation(self):
        for current in (4, True, '7', 0, float('nan')):
            with self.subTest(current=current), self.assertRaisesRegex(ValueError, 'conflict'):
                prepare_rpe_update('synthetic-a', 7, [{'id': 'synthetic-a', 'rpe': current}])

    def test_missing_current_value_is_not_assumed_empty(self):
        with self.assertRaisesRegex(ValueError, 'unavailable'):
            prepare_rpe_update('synthetic-a', 7, [{'id': 'synthetic-a'}])

    def test_invalid_records_fail_closed(self):
        for records in (None, {}, [None]):
            with self.subTest(records=records), self.assertRaisesRegex(ValueError, 'records'):
                prepare_rpe_update('synthetic-a', 7, records)

    def test_preflight_neither_mutates_records_nor_writes_unrelated_fields(self):
        before = deepcopy(self.records)
        draft = prepare_rpe_update('synthetic-a', 7, self.records)
        self.assertEqual(self.records, before)
        self.assertEqual(set(draft), {'activity_id', 'rpe'})

    def test_matching_readback_verifies_rating(self):
        draft = prepare_rpe_update('synthetic-a', 7, self.records)
        self.assertTrue(verify_rpe_readback(draft, {'id': 'synthetic-a', 'rpe': 7, 'feel': 2}))

    def test_acknowledgement_wrong_id_missing_or_wrong_rating_is_not_verified(self):
        draft = {'activity_id': 'synthetic-a', 'rpe': 7}
        for record in ({'success': True}, {'id': 'synthetic-b', 'rpe': 7},
                       {'id': 'synthetic-a'}, {'id': 'synthetic-a', 'rpe': 6},
                       {'id': 'synthetic-a', 'rpe': '7'}, None):
            with self.subTest(record=record):
                self.assertFalse(verify_rpe_readback(draft, record))

    def test_invalid_draft_cannot_verify_even_matching_invalid_record(self):
        for score in (True, None, 0, 11):
            self.assertFalse(verify_rpe_readback({'activity_id': 'synthetic-a', 'rpe': score},
                                               {'id': 'synthetic-a', 'rpe': score}))


if __name__ == '__main__':
    unittest.main()
