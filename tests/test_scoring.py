"""Synthetic regressions and deterministic invariant sweeps; no network or credentials."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scoring_cases import ROOT, workout, activity, request, progression, ready, corpus, replay_request, respond
from coach_engine.difficulty import score_workout
from coach_engine.scoring import parse
from coach_engine.models import InputError
from tools.run_scoring import FILES, VerificationError, run, verified_bytes
from tools.fetch_scoring import download, fetch


def state(req):
    return respond(req)["result"]["profile"]["threshold"]


def test_manifest():
    return json.dumps({"schema_version": 1, "algorithm_version": "5.0.0-experimental.1", "commit": "a" * 40,
                       "files": {p: {"bytes": len((ROOT / p).read_bytes()), "sha256": sha256((ROOT / p).read_bytes()).hexdigest()} for p in FILES}}, sort_keys=True).encode()


class Difficulty(unittest.TestCase):
    def test_synthetic_corpus_and_replay_stable(self):
        self.assertEqual(len(corpus()), 61)
        for row in corpus():
            with self.subTest(row=row["name"]):
                a = respond(request(workout=row["workout"]))
                b = respond(json.loads(json.dumps(request(workout=row["workout"]), sort_keys=True)))
                self.assertEqual(a, b)
                self.assertTrue(a["ok"])
                self.assertLessEqual(a["result"]["difficulty"], 10)
                self.assertGreaterEqual(a["result"]["difficulty"], 1)
                self.assertIn("parameters_sha256", a)

    def test_requested_over_under_order_and_equal_work(self):
        scores = [score_workout(row["workout"]) for row in corpus()[-7:]]
        self.assertEqual([s["work_seconds"] for s in scores], [1080, 1440, 2160, 2160, 2160, 2700, 3600])
        self.assertTrue(all(a["difficulty"] < b["difficulty"] for a, b in zip(scores, scores[1:])))
        for result in scores[2:5]:
            self.assertEqual(result["main_work_kj"], 540.)

    def test_more_intense_longer_work_shorter_or_harder_rests(self):
        baseline = score_workout(workout())["difficulty"]
        for w in (workout(minutes=10), workout(power=1.04), workout(rest=30), workout(rest_power=.75)):
            with self.subTest(w=w):
                self.assertGreater(score_workout(w)["factors"]["total_dose"], score_workout(workout())["factors"]["total_dose"])
                self.assertGreaterEqual(score_workout(w)["difficulty"], baseline)

    def test_equal_load_different_structure(self):
        # Identical power, work time and TOTAL recovery -> same simple sum(t*p^2).
        a, b = workout(reps=6, minutes=6, rest=120), workout(reps=3, minutes=12, rest=300)
        self.assertEqual(score_workout(a)["elapsed_seconds"], score_workout(b)["elapsed_seconds"])
        self.assertNotEqual(score_workout(a)["difficulty"], score_workout(b)["difficulty"])

    def test_zero_rest_splitting_and_final_rest(self):
        a, b = workout(reps=1, minutes=24), workout(reps=3, minutes=8, rest=0)
        self.assertEqual(score_workout(a)["difficulty"], score_workout(b)["difficulty"])
        b["blocks"][-1]["recovery"] = {"seconds": 600, "power_ftp": .5}
        self.assertEqual(score_workout(a)["difficulty"], score_workout(b)["difficulty"])

    def test_warmup_cooldown_add_dose_without_discounting_work(self):
        a = workout()
        base = score_workout(a)
        a["cooldown"][0]["seconds"] *= 2
        more = score_workout(a)
        self.assertEqual(base["factors"]["blocks"], more["factors"]["blocks"])
        self.assertGreater(more["factors"]["support_dose"], base["factors"]["support_dose"])

    def test_invariant_sweep(self):
        rng = random.Random(500)
        for _ in range(250):
            duration, reps, rest = rng.randint(2, 20), rng.randint(1, 8), rng.randint(10, 500)
            a = workout(reps=reps, minutes=duration, rest=rest)
            b = workout(reps=reps, minutes=duration + 1, rest=rest)
            c = workout(reps=reps, minutes=duration, rest=rest + 60)
            self.assertLessEqual(score_workout(a)["difficulty"], score_workout(b)["difficulty"])
            self.assertGreaterEqual(score_workout(a)["difficulty"], score_workout(c)["difficulty"])
        self.assertEqual(score_workout(workout(reps=1, minutes=600))["difficulty"], 10)

    def test_unsupported_missing_and_malformed(self):
        for category in ("mixed", "sprint", "strength", "unknown", [], None):
            self.assertFalse(respond(request(workout={**workout(), "category": category}))["ok"])
        missing = workout()
        del missing["blocks"][0]["recovery"]
        self.assertEqual(respond(request(workout=missing))["error"]["code"], "missing_data")
        for value in (None, "100", float("nan"), float("inf"), True, -1, 1e300):
            bad = workout()
            bad["blocks"][0]["segments"][0]["seconds"] = value
            self.assertFalse(respond(request(workout=bad))["ok"])
        for raw in ('{"a":1,"a":2}', '{"a":NaN}', '[] garbage', '[' * 1500):
            with self.assertRaises(InputError):
                parse(raw)
        for payload in (None, [], {}, request(workout=workout(), unknown=4), request(workout=workout(), source="official_intervals")):
            self.assertFalse(respond(payload)["ok"])
        bad = workout()
        bad["blocks"][0]["segments"][0]["power_ftp"] = None
        self.assertFalse(respond(request(workout=bad))["ok"])
        bad["blocks"][0]["segments"][0]["power_ftp"] = 1.5
        self.assertEqual(respond(request(workout=bad))["error"]["code"], "unsupported_workout")


class Progression(unittest.TestCase):
    def test_repeated_success_and_unknown_new_athlete(self):
        for history in ([], [activity("a", "2026-01-01")]):
            self.assertIsNone(state(progression(history))["level"])
        s = state(progression())
        self.assertEqual(s["level"], score_workout(workout())["difficulty"])
        self.assertEqual(s["confidence"], "moderate")
        self.assertEqual(s["supporting_ids"], ["a", "b"])

    def test_low_high_missing_rpe_and_recovery(self):
        for changes, expected in (({"rpe": 5}, True), ({"rpe": 10}, False), ({"rpe": None}, False),
                                  ({"recovery": "unknown"}, False), ({"recovery": "poor"}, False),
                                  ({"recovery_as_prescribed": None}, False)):
            history = [activity("a", "2026-01-01", **changes), activity("b", "2026-01-08", **changes)]
            self.assertEqual(state(progression(history))["level"] is not None, expected)
            self.assertEqual(state(progression(history))["evidence"][0]["rpe"], changes.get("rpe", 7))

    def test_partial_power_repeatability_and_phase_execution(self):
        for field, value in (("completed_seconds", 200), ("mean_power_watts", None), ("mean_power_watts", 180), ("mean_power_watts", 300)):
            row = activity("a", "2026-01-01")
            row["execution"][-1][field] = value
            self.assertFalse(state(progression([row]))["evidence"][0]["eligible_success"])
        w = workout(minutes=6, over_under=True)
        a = activity("a", "2026-01-01", w)
        # Averaging the over/unders away must not prove phase compliance.
        for phase in a["execution"]:
            phase["mean_power_watts"] = 250
        self.assertFalse(state(progression([a]))["evidence"][0]["eligible_success"])

    def test_no_fitness_decay_and_ftp_changes_preserve_evidence(self):
        initial = state(progression())
        stale = state(progression(as_of="2026-08-01"))
        self.assertEqual(initial["level"], stale["level"])
        self.assertEqual(stale["confidence"], "low")
        for ftp in (230, 280):
            changed = state(progression(current_ftp_watts=ftp))
            self.assertIsNone(changed["level"])
            self.assertEqual(changed["evidence"][0]["original_ftp_watts"], 250)
            self.assertEqual(changed["evidence"][0]["actual_main_work_kj"], 360)
            self.assertFalse(changed["evidence"][0]["current_anchor_comparable"])

    def test_failures_confounds_and_harder_sessions(self):
        base = progression()["history"]
        for limiter in ("schedule", "equipment", "illness", "fatigue", "physiological"):
            fails = []
            for i, day in enumerate(("2026-01-12", "2026-01-19")):
                r = activity("f" + str(i), day, limiter=limiter)
                r["execution"][-1]["completed_seconds"] = 100
                fails.append(r)
            s = state(progression(base + fails, as_of="2026-01-20"))
            self.assertEqual(s["level"], state(progression())["level"])
            self.assertEqual(s["challenged"], limiter == "physiological")
            self.assertFalse(state(progression(base + fails[:1], as_of="2026-01-20"))["challenged"])
        for r in fails:
            r["workout"] = workout(minutes=12)
        self.assertFalse(state(progression(base + fails, as_of="2026-01-20"))["challenged"])

    def test_duplicate_and_same_day_do_not_establish_progress(self):
        a = activity("a", "2026-01-01")
        self.assertIsNone(state(progression([a, a]))["level"])
        self.assertIsNone(state(progression([a, {**a, "id": "b"}]))["level"])
        self.assertEqual(respond(progression([a, {**a, "rpe": 8}]))["error"]["code"], "duplicate_conflict")
        self.assertEqual(respond(progression()), respond(progression(list(reversed(progression()["history"])))))

    def test_setting_and_comparison_key_are_not_pooled(self):
        for field, value in (("setting", "outdoor"), ("comparison_key", "different")):
            history = progression()["history"]
            history[0][field] = value
            self.assertIsNone(state(progression(history))["level"])

    def test_history_replay_multiple_blocks(self):
        replay = respond(replay_request())
        self.assertTrue(replay["ok"])
        levels = [r["profile"]["threshold"]["level"] for r in replay["result"]["snapshots"]]
        self.assertIsNone(levels[0])
        self.assertGreater(levels[5], levels[1])
        self.assertEqual(levels[7:10], [levels[7]] * 3)
        self.assertEqual(replay, respond(replay_request()))


class Classification(unittest.TestCase):
    def recommend(self, **changes):
        req = progression()
        req.update(operation="recommend", workout=workout(minutes=10), context=ready())
        req.update(changes)
        return respond(req)

    def test_productive_and_recovery_overrides(self):
        result = self.recommend()["result"]["classification"]
        self.assertEqual(result["relative_classification"], "Productive")
        self.assertEqual(result["decision"], "Build")
        for change in ({"fatigue": True}, {"recovery": "poor"}, {"illness": True}, {"injury": True}):
            changed = self.recommend(context={**ready(), **change})["result"]["classification"]
            self.assertEqual(changed["difficulty"], result["difficulty"])
            self.assertEqual(changed["relative_classification"], "Productive")
            self.assertEqual(changed["today_suitability"], "Not recommended")
            self.assertEqual(changed["decision"], "Ease")

    def test_constraints_unknowns_and_ftp_guard(self):
        for change in ({"race_conflict": True}, {"commitment_conflict": True}, {"objective_match": False}, {"time_available_seconds": 600}):
            self.assertEqual(self.recommend(context={**ready(), **change})["result"]["classification"]["today_suitability"], "Not recommended")
        for change in (None, {**ready(), "fatigue": None}, {**ready(), "recovery": "unknown"}):
            self.assertEqual(self.recommend(context=change)["result"]["classification"]["today_suitability"], "Insufficient evidence")
        self.assertEqual(self.recommend(history=[])["result"]["classification"]["relative_classification"], "Insufficient evidence")
        self.assertFalse(self.recommend(current_ftp_watts=280)["ok"])

    def test_boundaries_and_category_independence(self):
        from coach_engine.classification import classify
        progress = respond(progression())["result"]
        level = progress["profile"]["threshold"]["level"]
        for delta, label in ((-1.1, "Easy"), (-1, "Easy"), (-.9, "Achievable"), (.3, "Achievable"), (.4, "Productive"), (1, "Productive"), (1.1, "Stretch"), (2, "Stretch"), (2.1, "Not recommended")):
            w = {"category": "threshold", "difficulty": level + delta, "elapsed_seconds": 2000}
            self.assertEqual(classify(w, progress, ready())["relative_classification"], label)
        self.assertFalse(self.recommend(boundaries={"easy": 1, "achievable": 0, "productive": 2, "stretch": 3})["ok"])
        self.assertEqual(self.recommend(workout=workout("tempo", power=.82))["result"]["classification"]["relative_classification"], "Insufficient evidence")


class Distribution(unittest.TestCase):
    def test_verified_isolated_execution_and_errors(self):
        raw = test_manifest()
        digest = sha256(raw).hexdigest()
        req = request(workout=workout())
        result = run(ROOT, raw, digest, "a" * 40, json.dumps(req).encode())
        self.assertEqual(json.loads(result.stdout), respond(req))
        for data in (b'{bad', b'\xff', b'null', b'{"schema_version":NaN}'):
            result = run(ROOT, raw, digest, "a" * 40, data)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(json.loads(result.stdout)["ok"])

    def test_integrity_commit_and_unavailable_python(self):
        raw = test_manifest()
        digest = sha256(raw).hexdigest()
        for altered, pin, commit in ((raw + b' ', digest, 'a'*40), (raw, digest, 'main'), (raw, digest, 'b'*40)):
            with self.assertRaises(VerificationError):
                verified_bytes(ROOT, altered, pin, commit)
        changed = json.loads(raw)
        changed["files"][FILES[0]]["sha256"] = "0" * 64
        modified = json.dumps(changed).encode()
        with self.assertRaises(VerificationError):
            verified_bytes(ROOT, modified, sha256(modified).hexdigest(), 'a'*40)
        with self.assertRaises(FileNotFoundError):
            run(ROOT, raw, digest, "a"*40, b'{}', executable="/nonexistent/python")
        with patch("tools.run_scoring.subprocess.run", side_effect=AssertionError("must not execute")):
            with self.assertRaises(VerificationError):
                run(ROOT, raw + b' ', digest, "a"*40, b'{}')

    @patch("tools.fetch_scoring.fetch")
    def test_verified_public_fetch_and_no_partial_bundle(self, mocked):
        raw = test_manifest()
        mocked.side_effect = lambda commit, path, limit: (ROOT / path).read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "bundle"
            self.assertEqual(download(raw, sha256(raw).hexdigest(), 'a'*40, target), len(FILES))
            verified_bytes(target, raw, sha256(raw).hexdigest(), 'a'*40)
            with self.assertRaises(VerificationError):
                download(raw, sha256(raw).hexdigest(), 'a'*40, target)
            mocked.side_effect = lambda *args: b'corrupt'
            with self.assertRaises(VerificationError):
                download(raw, sha256(raw).hexdigest(), 'a'*40, Path(tmp) / 'bad')
            self.assertFalse((Path(tmp) / 'bad').exists())
        for path in ('../evil.py', 'https://example.org', 'athlete-id'):
            with self.assertRaises(VerificationError):
                fetch('a'*40, path, 100)

class AdversarialRegression(unittest.TestCase):
    def test_checked_in_fixtures_and_examples_are_reproducible(self):
        self.assertEqual(json.loads((ROOT / 'tests/fixtures/scoring-workouts.json').read_text()), corpus())
        for path in (ROOT / 'examples/scoring').glob('*.json'):
            self.assertTrue(respond(json.loads(path.read_text()))['ok'], path.name)

    def test_candidate_skill_generation_and_existing_release_are_separate(self):
        from tools.export_engine import skill_text, notes
        self.assertEqual((ROOT / 'skills/cycling-coach/SKILL.md').read_text(), skill_text(notes()))
        pin = json.loads((ROOT / 'release.json').read_text())
        archived = ROOT / 'releases' / pin['version'] / 'SKILL.md'
        shipped = archived if archived.exists() else ROOT / 'skills/cycling-coach/SKILL.md'
        self.assertEqual(sha256(shipped.read_bytes()).hexdigest(), pin['sha256'])
        engine = (ROOT / 'engine.md').read_text()
        for phrase in ('v4.x active chat stays on v4.x', 'no extra approval', 'qualitative Build / Hold / Ease',
                       'Do not feed its activity summaries', 'a single failure cannot lower fitness',
                       'never interpolate athlete data', 'No calendar'):
            # Existing calendar approval wording lives in the shipped README loader.
            text = engine if phrase != 'No calendar' else (ROOT / 'README.md').read_text()
            self.assertIn(phrase, text)

    def test_cannot_gain_level_from_saturation_or_missing_original_ftp(self):
        for w in (workout(reps=1, minutes=600), {**workout(), 'ftp_watts': None}):
            rows = [activity('a', '2026-01-01'), activity('b', '2026-01-08')]
            for row in rows:
                row['workout'] = w
                row['execution'] = None
            self.assertIsNone(state(progression(rows))['level'])
        rows = [activity('a', '2026-01-01', workout(reps=1, minutes=600)),
                activity('b', '2026-01-08', workout(reps=1, minutes=600))]
        self.assertIn('score_saturated', state(progression(rows))['evidence'][0]['reasons'])
        self.assertIsNone(state(progression(rows))['level'])

    def test_single_harder_success_and_stale_easy_successes(self):
        rows = progression()['history']
        rows.append(activity('hard', '2026-01-15', workout(minutes=10)))
        self.assertEqual(state(progression(rows, as_of='2026-01-16'))['level'], state(progression())['level'])
        rows.extend([activity('easy1', '2026-06-01', workout(minutes=4)), activity('easy2', '2026-06-08', workout(minutes=4))])
        self.assertEqual(state(progression(rows, as_of='2026-06-09'))['confidence'], 'low')

    def test_independent_categories_and_high_confidence(self):
        rows = [activity(str(i), f'2026-01-{i:02}') for i in (1, 3, 5, 7)]
        result = respond(progression(rows))['result']
        self.assertEqual(result['profile']['threshold']['confidence'], 'high')
        for category, value in result['profile'].items():
            if category != 'threshold':
                self.assertIsNone(value['level'])

    def test_bad_boundaries_extreme_numbers_future_dates_and_replay(self):
        req = dict(progression(), operation='recommend', workout=workout(), context=ready())
        for bounds in ([], 'oops', 3, {'easy': float('nan'), 'achievable': 0, 'productive': 1, 'stretch': 2}):
            self.assertFalse(respond({**req, 'boundaries': bounds})['ok'])
        w = workout()
        w['ftp_watts'] = 10 ** 1000
        self.assertFalse(respond(request(workout=w))['ok'])
        self.assertFalse(respond(progression(as_of='2025-01-01'))['ok'])
        bad = replay_request()
        bad['dates'].reverse()
        self.assertFalse(respond(bad)['ok'])
        timeline = respond(replay_request())['result']['snapshots']
        self.assertIsNone(timeline[0]['changes']['threshold']['level'])
        self.assertIn('Repeated comparable', timeline[1]['changes']['threshold']['explanation'])

    def test_untrusted_strings_remain_data_and_no_network_modules(self):
        import ast
        row = activity('__import__("os").system("false")', '2026-01-01', comparison_key='$(touch /tmp/never)')
        self.assertTrue(respond(progression([row]))['ok'])
        for path in (ROOT / 'skills/cycling-coach/scripts').glob('*.py'):
            tree = ast.parse(path.read_text())
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    self.assertTrue(all(n.name.split('.')[0] not in ('urllib', 'socket', 'subprocess', 'requests', 'os') for n in node.names))
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    self.assertNotIn(node.func.id, ('exec', 'eval', 'compile', '__import__'))

    def test_optional_release_metadata_backward_compatibility(self):
        from tools.check_release import check_computation
        self.assertIn('qualitative', check_computation(json.loads((ROOT / 'releases/v4.8/release.json').read_text())))
        raw = test_manifest()
        with patch('tools.fetch_scoring.download', return_value=8) as download_mock:
            manifest = json.loads(raw)
            text = check_computation({'computation': {'manifest': manifest, 'manifest_sha256': 'trusted'}})
            self.assertIn('nothing executed', text)
            self.assertEqual(download_mock.call_args.args[0], (json.dumps(manifest, indent=2, sort_keys=True)+'\n').encode())

    def test_symlink_extra_file_and_python_failure_fallback(self):
        raw = test_manifest()
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            for path in FILES:
                p = target / path
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes((ROOT / path).read_bytes())
            # An unrelated Python module must never enter the staged package.
            (target / 'skills/cycling-coach/scripts/evil.py').write_text('raise RuntimeError("executed")')
            self.assertEqual(run(target, raw, sha256(raw).hexdigest(), 'a'*40, json.dumps(request(workout=workout())).encode()).returncode, 0)
            p = target / FILES[0]
            p.unlink()
            p.symlink_to(ROOT / FILES[0])
            with self.assertRaises(VerificationError):
                verified_bytes(target, raw, sha256(raw).hexdigest(), 'a'*40)
        from tools import run_scoring
        with patch.object(sys, 'argv', ['runner', '--manifest', '/nonexistent', '--manifest-sha256', '0'*64, '--commit', 'a'*40]), patch('builtins.print') as printed:
            self.assertEqual(run_scoring.main(), 3)
            output = json.loads(printed.call_args.args[0])
            self.assertFalse(output['executed'])
            self.assertEqual(output['fallback'], 'qualitative')


class AdditionalStructureChecks(unittest.TestCase):
    def test_repeatability_is_distinct_from_phase_compliance(self):
        row = activity('fade', '2026-01-01')
        row['execution'][0]['mean_power_watts'] = 260
        row['execution'][-1]['mean_power_watts'] = 240
        e = state(progression([row]))['evidence'][0]
        self.assertNotIn('missing_or_unmatched_power', e['reasons'])
        self.assertIn('missing_or_unstable_execution', e['reasons'])

    def test_intensity_monotonicity_in_each_category(self):
        for category, power, minutes in (('endurance', .65, 90), ('tempo', .82, 15), ('sweet_spot', .90, 12),
                                         ('threshold', 1., 8), ('vo2_max', 1.15, 3), ('anaerobic', 1.5, .5)):
            a = score_workout(workout(category, 3, minutes, power))
            b = score_workout(workout(category, 3, minutes, power + .02))
            self.assertLess(a['factors']['total_dose'], b['factors']['total_dose'])

    def test_vo2_on_off_sets_and_progressive_carryover(self):
        continuous_set = workout('vo2_max', 20, .5, 1.2, 30)
        sets = deepcopy(continuous_set)
        sets['blocks'][9]['recovery']['seconds'] = 240
        a, b = score_workout(continuous_set), score_workout(sets)
        self.assertGreater(a['factors']['total_dose'], b['factors']['total_dose'])
        self.assertEqual(a['work_seconds'], b['work_seconds'])
        factors = a['factors']['blocks']
        self.assertEqual(factors[0]['carryover_dose'], 0)
        self.assertGreater(factors[-1]['carryover_dose'], factors[1]['carryover_dose'])

    def test_over_under_variability_is_retained(self):
        steady = workout(minutes=6)
        variable = deepcopy(steady)
        for block in variable['blocks']:
            block['segments'] = [{'seconds': 180, 'power_ftp': .9}, {'seconds': 180, 'power_ftp': 1.1}]
        a, b = score_workout(steady), score_workout(variable)
        self.assertEqual(a['main_work_kj'], b['main_work_kj'])
        self.assertGreater(b['difficulty'], a['difficulty'])

    def test_runner_timeout_is_explicit_qualitative_fallback(self):
        from tools import run_scoring
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'manifest.json'
            raw = test_manifest()
            path.write_bytes(raw)
            args = ['runner', '--manifest', str(path), '--manifest-sha256', sha256(raw).hexdigest(), '--commit', 'a'*40]
            with patch.object(sys, 'argv', args), patch('tools.run_scoring.run', side_effect=subprocess.TimeoutExpired('python', 30)), patch('builtins.print') as printed:
                # Input is synthetic; no stdin dependency in this failure simulation.
                from io import BytesIO
                with patch.object(sys, 'stdin') as stream:
                    stream.buffer = BytesIO(b'{}')
                    self.assertEqual(run_scoring.main(), 3)
                self.assertEqual(json.loads(printed.call_args.args[0])['fallback'], 'qualitative')


class CandidateManifest(unittest.TestCase):
    def test_committed_manifest_matches_bundle_and_reproduces_recorded_output(self):
        raw = (ROOT / 'docs/scoring-manifest.candidate.json').read_bytes()
        record = json.loads((ROOT / 'docs/scoring-candidate-results.json').read_text())
        manifest, files = verified_bytes(ROOT, raw, record['manifest_sha256'], record['code_commit'])
        self.assertEqual(manifest['algorithm_version'], record['algorithm_version'])
        result = run(ROOT, raw, record['manifest_sha256'], record['code_commit'], (ROOT / 'examples/scoring/recommend.json').read_bytes())
        output = json.loads(result.stdout)
        self.assertEqual(output['parameters_sha256'], record['parameters_sha256'])
        self.assertEqual(output['result']['classification'], record['recommendation'])


if __name__ == "__main__":
    unittest.main()
