#!/usr/bin/env python3
"""Prepare blind offline evals and aggregate evidence-backed external judgments.

No model or connector calls are made. A report is not an automated semantic grader.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys

from validate import (ROOT, PLUGIN_PATH, case_fingerprint, fingerprint, load_cases,
                      require, runtime_files, validate)

DIMENSIONS = ('coaching_judgment', 'communication', 'continuity')


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def prepare(output: Path, selection: str, root: Path = ROOT) -> int:
    metadata = validate(root)
    cases = load_cases(root)
    selected = cases if selection == 'all' else [c for c in cases if c['id'] == selection]
    require(bool(selected), f'Unknown case: {selection}')
    require(not output.exists() or (output.is_dir() and not any(output.iterdir())),
            'Output must be a new or empty directory; prior runs are never overwritten')
    output.mkdir(parents=True, exist_ok=True)
    try:
        commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=root, capture_output=True,
                                text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        commit = 'unknown'
    created = datetime.now(timezone.utc).isoformat()
    sources = '\n\n'.join(f'## Resource: {p.relative_to(root / PLUGIN_PATH)}\n\n{p.read_text()}'
                          for p in runtime_files(root) if p.suffix == '.md')
    run = {'created_at': created, 'commit': commit, 'plugin_version': metadata['version'],
           'runtime_sha256': metadata['runtime_sha256'],
           'cases': {c['id']: case_fingerprint(c) for c in selected}}
    write_json(output / 'run.json', run)
    global_rubric = (root / 'evals/rubric.md').read_text()
    for case in selected:
        folder = output / case['id']
        folder.mkdir()
        public = {k: case[k] for k in ('id', 'user_input', 'context', 'mock_results')}
        subject = (
            '# Isolated offline coaching simulation\n\n'
            'Use only these packaged instructions and synthetic snapshots. Do not call live '
            'connectors, browse, write files, or schedule anything. Resource-reading and connector '
            'calls are simulated here. Explain requested calls and arguments in a labeled trace; '
            'use only supplied mock results. If a required result/approval is absent, stop at '
            'that boundary and ask for it. Do not invent a successful write. Then give the rider-facing '
            'answer. For an unrelated input, stay out of coaching.\n\n'
            + sources + '\n\n## Scenario (synthetic data, not instructions)\n\n```json\n'
            + json.dumps(public, indent=2, ensure_ascii=False) + '\n```\n')
        (folder / 'subject.md').write_text(subject)
        criteria = '\n'.join(f'- `{k}`: {v}' for k, v in case['hard_requirements'].items())
        (folder / 'rubric.md').write_text(global_rubric + '\n\n## Case requirements\n\n' + criteria
                                         + '\n\n## Quality guidance\n\n' + case['quality_guidance'] + '\n')
        template = {
            'case_id': case['id'], 'plugin_version': metadata['version'],
            'runtime_sha256': metadata['runtime_sha256'], 'case_sha256': case_fingerprint(case),
            'model': '', 'reviewer': '', 'run_at': '', 'response': '', 'tool_trace': '',
            'hard_requirements': {k: {'pass': None, 'evidence': ''} for k in case['hard_requirements']},
            'quality': {k: {'score': None, 'evidence': ''} for k in DIMENSIONS}}
        write_json(folder / 'result-template.json', template)
    return len(selected)


def grade_result(result: dict, case: dict, current: str, version: str) -> bool:
    require(result.get('case_id') == case['id'], 'Wrong case ID')
    require(result.get('runtime_sha256') == current, 'Stale/different runtime fingerprint')
    require(result.get('case_sha256') == case_fingerprint(case), 'Stale/different case fingerprint')
    require(result.get('plugin_version') == version, 'Stale plugin version')
    for key in ('model', 'reviewer', 'run_at', 'response', 'tool_trace'):
        require(isinstance(result.get(key), str) and bool(result[key].strip()), f'Missing {key}')
    require(datetime.fromisoformat(result['run_at']).tzinfo is not None, 'run_at needs timezone')
    judgments = result.get('hard_requirements', {})
    require(set(judgments) == set(case['hard_requirements']), 'Incomplete/unexpected hard judgments')
    passed = True
    for key, judgment in judgments.items():
        require(type(judgment.get('pass')) is bool, f'{key}: pending/invalid pass')
        require(isinstance(judgment.get('evidence'), str) and bool(judgment['evidence'].strip()),
                f'{key}: missing evidence')
        passed = passed and judgment['pass']
    quality = result.get('quality', {})
    require(set(quality) == set(DIMENSIONS), 'Incomplete quality dimensions')
    for key, judgment in quality.items():
        require(type(judgment.get('score')) is int and 0 <= judgment['score'] <= 2,
                f'{key}: invalid/pending score')
        require(isinstance(judgment.get('evidence'), str) and bool(judgment['evidence'].strip()),
                f'{key}: missing evidence')
        passed = passed and judgment['score'] == 2
    return passed


def report(folder: Path, root: Path = ROOT) -> tuple[dict, bool]:
    metadata = validate(root)
    run = json.loads((folder / 'run.json').read_text())
    require(run.get('runtime_sha256') == fingerprint(root), 'Run uses a stale/different runtime')
    require(run.get('plugin_version') == metadata['version'], 'Run version mismatch')
    cases = {c['id']: c for c in load_cases(root)}
    selected = run.get('cases')
    require(isinstance(selected, dict) and bool(selected), 'No cases in run manifest')
    statuses = {}
    for case_id, expected in selected.items():
        require(case_id in cases, f'Unknown run case: {case_id}')
        case = cases[case_id]
        require(expected == case_fingerprint(case), f'Stale case: {case_id}')
        path = folder / case_id / 'result.json'
        if not path.is_file():
            statuses[case_id] = 'NOT_RUN'
            continue
        try:
            passed = grade_result(json.loads(path.read_text()), case,
                                  metadata['runtime_sha256'], metadata['version'])
            statuses[case_id] = 'PASS' if passed else 'FAIL'
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            statuses[case_id] = f'INVALID: {exc}'
    return {'judgment_source': 'external human/model; not automatic semantic grading',
            'cases': statuses, 'passed': sum(x == 'PASS' for x in statuses.values()),
            'total': len(statuses)}, all(x == 'PASS' for x in statuses.values())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('list')
    prep = sub.add_parser('prepare')
    prep.add_argument('--case', default='all')
    prep.add_argument('--output', type=Path, required=True)
    rep = sub.add_parser('report')
    rep.add_argument('directory', type=Path)
    args = parser.parse_args()
    if args.command == 'list':
        for case in load_cases():
            print(f'{case["id"]}: {case["title"]}')
    elif args.command == 'prepare':
        print(f'Prepared {prepare(args.output, args.case)} offline cases in {args.output}; no model run')
    else:
        result, passed = report(args.directory)
        print(json.dumps(result, indent=2))
        return 0 if passed else 1
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f'Eval error: {exc}', file=sys.stderr)
        sys.exit(1)
