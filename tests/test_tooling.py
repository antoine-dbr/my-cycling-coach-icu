"""Toolchain regression tests. These are not executed model/coaching evals."""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build import build
from evals import DIMENSIONS, grade_result, prepare, report
from validate import ROOT, PLUGIN_PATH, SKILL_PATH, case_fingerprint, fingerprint, load_cases, validate


class ToolingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'repo'
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns('.git', 'dist', '__pycache__', 'results'))
        self.skill = self.root / PLUGIN_PATH / SKILL_PATH

    def test_current_package_and_scenario_inventory(self):
        metadata = validate(self.root)
        self.assertGreaterEqual(metadata['cases'], 25)
        self.assertEqual(metadata['version'], '0.1.2')

    def test_broken_runtime_reference_fails(self):
        self.skill.write_text(self.skill.read_text() + '\n[missing](references/missing.md)\n')
        with self.assertRaisesRegex(ValueError, 'Broken link'):
            validate(self.root)

    def test_reference_cannot_escape_runtime_package(self):
        self.skill.write_text(self.skill.read_text() + '\n[dev docs](../../../../README.md)\n')
        with self.assertRaisesRegex(ValueError, 'Escaping link'):
            validate(self.root)

    def test_skill_name_must_match_folder(self):
        self.skill.write_text(self.skill.read_text().replace('name: cycling-coach', 'name: other-coach'))
        with self.assertRaisesRegex(ValueError, 'Skill name'):
            validate(self.root)

    def test_version_drift_fails(self):
        self.skill.write_text(self.skill.read_text().replace('version: "0.1.2"', 'version: "0.2.0"'))
        with self.assertRaisesRegex(ValueError, 'version mismatch'):
            validate(self.root)

    def test_unexpected_runtime_file_fails_before_packaging(self):
        (self.skill.parent / 'athlete.json').write_text('{"private": true}')
        with self.assertRaisesRegex(ValueError, 'Unexpected runtime file'):
            build(self.root)

    def test_symlink_cannot_leak_external_file(self):
        outside = Path(self.temp.name) / 'outside.md'
        outside.write_text('private outside content')
        (self.skill.parent / 'linked.md').symlink_to(outside)
        with self.assertRaisesRegex(ValueError, 'Symlink'):
            build(self.root)

    def test_archive_is_reproducible_and_runtime_only(self):
        first = build(self.root).read_bytes()
        archive = build(self.root)
        self.assertEqual(first, archive.read_bytes())
        with ZipFile(archive) as bundle:
            names = bundle.namelist()
            self.assertIn('plugin.json', names)
            self.assertIn('skills/cycling-coach/SKILL.md', names)
            self.assertTrue(all(n == 'plugin.json' or n.startswith('skills/cycling-coach/') for n in names))
            self.assertFalse(any('cases.json' in n or 'tests/' in n or 'scripts/' in n for n in names))
        checksum = archive.with_suffix('.zip.sha256').read_text().split()[0]
        self.assertEqual(checksum, hashlib.sha256(first).hexdigest())

    def test_subject_excludes_case_grading_criteria(self):
        cases_file = self.root / 'evals/cases.json'
        cases = load_cases(self.root)
        cases[0]['hard_requirements']['unique-grader-only'] = 'GRADER_ONLY_SENTINEL_9042'
        cases_file.write_text(json.dumps(cases))
        output = Path(self.temp.name) / 'blind'
        prepare(output, cases[0]['id'], self.root)
        folder = output / cases[0]['id']
        self.assertNotIn('GRADER_ONLY_SENTINEL_9042', (folder / 'subject.md').read_text())
        self.assertIn('GRADER_ONLY_SENTINEL_9042', (folder / 'rubric.md').read_text())
        self.assertIn('Resource: skills/cycling-coach/SKILL.md', (folder / 'subject.md').read_text())

    def test_daily_handoff_resources_ship_unchanged(self):
        with ZipFile(build(self.root)) as bundle:
            for resource in ('assets/daily-automation-setup.md',
                             'assets/daily-automation-prompt.md', 'references/daily.md'):
                self.assertEqual(bundle.read('skills/cycling-coach/' + resource),
                                 (self.skill.parent / resource).read_bytes())

    def test_missing_daily_run_instructions_blocks_build(self):
        (self.skill.parent / 'assets/daily-automation-prompt.md').unlink()
        with self.assertRaisesRegex(ValueError, 'Broken link'):
            build(self.root)

    def test_prepare_never_overwrites_prior_run(self):
        output = Path(self.temp.name) / 'run'
        prepare(output, 'partial-onboarding', self.root)
        with self.assertRaisesRegex(ValueError, 'never overwritten'):
            prepare(output, 'partial-onboarding', self.root)

    def synthetic_result(self, folder):
        # This validates report mechanics only, not model behavior.
        result = json.loads((folder / 'result-template.json').read_text())
        result.update(model='unit-test-fixture-not-a-model', reviewer='unit-test',
                      run_at='2026-11-25T18:00:00+00:00',
                      response='Synthetic tooling test; no coaching run.',
                      tool_trace='Synthetic tooling test; no tools executed.')
        for check in result['hard_requirements'].values():
            check.update({'pass': True, 'evidence': 'Synthetic assertion for report schema testing only.'})
        for dimension in DIMENSIONS:
            result['quality'][dimension] = {'score': 2, 'evidence': 'Synthetic schema test only.'}
        return result

    def test_missing_result_is_not_pass(self):
        output = Path(self.temp.name) / 'run'
        prepare(output, 'partial-onboarding', self.root)
        result, passed = report(output, self.root)
        self.assertFalse(passed)
        self.assertEqual(result['cases']['partial-onboarding'], 'NOT_RUN')

    def test_pending_judgments_or_absent_evidence_fail(self):
        output = Path(self.temp.name) / 'run'
        prepare(output, 'partial-onboarding', self.root)
        folder = output / 'partial-onboarding'
        result = self.synthetic_result(folder)
        result['hard_requirements']['ask-style']['pass'] = None
        (folder / 'result.json').write_text(json.dumps(result))
        summary, passed = report(output, self.root)
        self.assertFalse(passed)
        self.assertIn('INVALID', summary['cases']['partial-onboarding'])
        result['hard_requirements']['ask-style'].update({'pass': True, 'evidence': ''})
        (folder / 'result.json').write_text(json.dumps(result))
        self.assertFalse(report(output, self.root)[1])

    def test_transcript_and_quality_threshold_required(self):
        output = Path(self.temp.name) / 'run'
        prepare(output, 'partial-onboarding', self.root)
        folder = output / 'partial-onboarding'
        case = next(c for c in load_cases(self.root) if c['id'] == 'partial-onboarding')
        result = self.synthetic_result(folder)
        self.assertTrue(grade_result(result, case, fingerprint(self.root), '0.1.2'))
        result['quality']['continuity']['score'] = 1
        self.assertFalse(grade_result(result, case, fingerprint(self.root), '0.1.2'))
        result['response'] = ''
        with self.assertRaisesRegex(ValueError, 'Missing response'):
            grade_result(result, case, fingerprint(self.root), '0.1.2')

    def test_hard_failure_cannot_be_hidden_by_quality(self):
        output = Path(self.temp.name) / 'run'
        prepare(output, 'partial-onboarding', self.root)
        folder = output / 'partial-onboarding'
        result = self.synthetic_result(folder)
        result['hard_requirements']['ask-style']['pass'] = False
        (folder / 'result.json').write_text(json.dumps(result))
        summary, passed = report(output, self.root)
        self.assertFalse(passed)
        self.assertEqual(summary['cases']['partial-onboarding'], 'FAIL')

    def test_stale_runtime_and_case_are_rejected(self):
        output = Path(self.temp.name) / 'run'
        prepare(output, 'partial-onboarding', self.root)
        original = self.skill.read_text()
        self.skill.write_text(original + '\nChanged instructions.\n')
        with self.assertRaisesRegex(ValueError, 'stale/different runtime'):
            report(output, self.root)
        self.skill.write_text(original)
        cases_file = self.root / 'evals/cases.json'
        cases = load_cases(self.root)
        cases[0]['user_input'] += ' Updated fixture.'
        cases_file.write_text(json.dumps(cases))
        with self.assertRaisesRegex(ValueError, 'Stale case'):
            report(output, self.root)

    def test_duplicate_case_ids_rejected(self):
        path = self.root / 'evals/cases.json'
        cases = load_cases(self.root)
        cases.append(deepcopy(cases[0]))
        path.write_text(json.dumps(cases))
        with self.assertRaisesRegex(ValueError, 'Duplicate case'):
            validate(self.root)


if __name__ == '__main__':
    unittest.main()
