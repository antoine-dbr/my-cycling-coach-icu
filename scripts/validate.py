#!/usr/bin/env python3
"""Offline structural validation for this repository's deliberately small format."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from workouts import validate_workouts

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_PATH = Path('plugins/my-cycling-coach-icu')
SKILL_PATH = Path('skills/cycling-coach/SKILL.md')
NAME = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')
LINK = re.compile(r'\[[^\]]*\]\(([^)]+)\)')


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def runtime_files(root: Path = ROOT) -> list[Path]:
    plugin = root / PLUGIN_PATH
    require(plugin.is_dir() and not plugin.is_symlink(), 'Missing/linked plugin directory')
    files = []
    for path in sorted(plugin.rglob('*')):
        require(not path.is_symlink(), f'Symlink forbidden in runtime: {path}')
        if path.is_dir():
            continue
        rel = path.relative_to(plugin)
        require(path.is_file(), f'Not a regular file: {rel}')
        require(rel == Path('plugin.json') or
                (rel.parts[0] == 'skills' and path.suffix == '.md'),
                f'Unexpected runtime file: {rel}')
        files.append(path)
    return files


def fingerprint(root: Path = ROOT) -> str:
    digest = hashlib.sha256()
    for path in runtime_files(root):
        digest.update(path.relative_to(root / PLUGIN_PATH).as_posix().encode())
        digest.update(b'\0')
        digest.update(path.read_bytes())
        digest.update(b'\0')
    return digest.hexdigest()


def load_cases(root: Path = ROOT) -> list[dict]:
    cases = json.loads((root / 'evals/cases.json').read_text())
    require(isinstance(cases, list) and bool(cases), 'No eval cases')
    seen = set()
    for case in cases:
        case_id = case.get('id', '')
        require(bool(NAME.fullmatch(case_id)), f'Invalid case ID: {case_id}')
        require(case_id not in seen, f'Duplicate case: {case_id}')
        seen.add(case_id)
        for key in ('title', 'user_input', 'quality_guidance'):
            require(isinstance(case.get(key), str) and bool(case[key].strip()),
                    f'{case_id}: missing {key}')
        require(isinstance(case.get('tags'), list) and bool(case['tags']) and
                all(isinstance(x, str) and x for x in case['tags']), f'{case_id}: tags')
        require(isinstance(case.get('context'), dict), f'{case_id}: context')
        require(isinstance(case.get('mock_results'), dict), f'{case_id}: mock_results')
        checks = case.get('hard_requirements')
        require(isinstance(checks, dict) and bool(checks), f'{case_id}: requirements')
        require(all(NAME.fullmatch(k) and isinstance(v, str) and v.strip()
                    for k, v in checks.items()), f'{case_id}: invalid requirements')
    return cases


def case_fingerprint(case: dict) -> str:
    return hashlib.sha256(json.dumps(case, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def validate(root: Path = ROOT) -> dict:
    root = root.resolve()
    plugin = root / PLUGIN_PATH
    files = runtime_files(root)
    manifest = json.loads((plugin / 'plugin.json').read_text())
    require(manifest.get('$schema') ==
            'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json', 'Manifest schema')
    require(manifest.get('name') == 'my-cycling-coach-icu', 'Manifest name')
    require(bool(re.fullmatch(r'\d+\.\d+\.\d+', manifest.get('version', ''))), 'Version')
    require(bool(manifest.get('description')), 'Manifest description')
    ext = manifest.get('extensions', {}).get('com.openai', {})
    require(ext.get('onboardingSkill') == './' + SKILL_PATH.as_posix(), 'Onboarding entry')
    require(bool(ext.get('interface', {}).get('displayName')), 'Display name')
    skill = plugin / SKILL_PATH
    body = skill.read_text()
    parts = body.split('---\n', 2)
    require(body.startswith('---\n') and len(parts) == 3, 'Skill YAML delimiters')
    # Project convention: two plain scalar metadata fields plus a quoted version.
    # This is intentionally not a general YAML parser or full upstream schema validator.
    header = parts[1]
    name = re.search(r'^name: ([a-z0-9-]+)$', header, re.M)
    description = re.search(r'^description: (.+)$', header, re.M)
    require(name is not None and name[1] == skill.parent.name and len(name[1]) <= 64,
            'Skill name must match folder')
    require(description is not None and 0 < len(description[1]) <= 200, 'Skill description')
    require(f'  version: "{manifest["version"]}"' in header, 'Skill/manifest version mismatch')
    require(bool(parts[2].strip()) and len(body.splitlines()) < 500, 'Skill body size')
    require(all(ord(c) >= 32 or c in '\n\t' for c in body), 'Control characters in skill')
    validate_workouts((skill.parent / 'assets/workout-library.md').read_text())
    # Check runtime and repository documentation references at their actual file locations.
    for doc in sorted(root.rglob('*.md')):
        if any(p in ('.git', 'dist', '__pycache__', 'results') for p in doc.relative_to(root).parts):
            continue
        for target in LINK.findall(doc.read_text()):
            url = urlsplit(target.strip('<>'))
            if url.scheme or not url.path:
                continue
            resolved = (doc.parent / unquote(url.path)).resolve()
            boundary = plugin if doc.is_relative_to(plugin) else root
            require(resolved.is_relative_to(boundary), f'Escaping link in {doc}: {target}')
            require(resolved.is_file(), f'Broken link in {doc}: {target}')
    marketplace = json.loads((root / '.agents/plugins/marketplace.json').read_text())
    entries = marketplace.get('plugins', [])
    require(len(entries) == 1, 'Expected one development marketplace entry')
    require(entries[0].get('name') == manifest['name'], 'Marketplace identity')
    require(entries[0].get('source', {}).get('path') == './' + PLUGIN_PATH.as_posix(),
            'Marketplace path')
    cases = load_cases(root)
    tags = {tag for case in cases for tag in case['tags']}
    require({'onboarding', 'memory', 'illness', 'weekly', 'ad-hoc', 'access', 'activation'} <= tags,
            'Missing scenario category')
    return {'version': manifest['version'], 'runtime_files': len(files),
            'cases': len(cases), 'runtime_sha256': fingerprint(root)}


if __name__ == '__main__':
    try:
        print(json.dumps(validate(), indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f'Validation failed: {exc}', file=sys.stderr)
        sys.exit(1)
