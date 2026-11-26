#!/usr/bin/env python3
"""Offline preflight for expanded workout drafts and explicit rider constraints.

Not a workout generator, connector parser, or model-behavior evaluator.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from workouts import CATEGORIES


def validate_prescription(workout: dict, preferences: dict) -> None:
    def require(ok: bool, message: str) -> None:
        if not ok:
            raise ValueError(message)

    def integer(value, name, minimum=1):
        require(type(value) is int and value >= minimum, f'{name}: invalid seconds')
        return value

    require(isinstance(workout, dict) and isinstance(preferences, dict), 'expected objects')
    category = workout.get('category')
    require(category in CATEGORIES, 'unknown category')
    environment = workout.get('environment')
    require(environment in ('indoor', 'outdoor'), 'unknown environment')
    require(environment in preferences.get('allowed_environments', []), 'environment not permitted')
    require(preferences.get('restrictions_resolved') is True, 'restrictions unresolved')
    if CATEGORIES[category] == 15:
        require(preferences.get('hard_work_allowed') is True, 'hard work not permitted')
    source = workout.get('source')
    require(source in ('custom', 'saved'), 'unknown workout source')
    if source == 'custom':
        require(preferences.get('custom_allowed') is True, 'custom work not permitted')
    else:
        require(workout.get('library_id') in preferences.get('allowed_library_ids', [])
                and bool(workout.get('library_id')), 'saved workout ID not permitted')
    budget = integer(preferences.get('time_budget_seconds'), 'time budget')
    access = integer(workout.get('extra_access_seconds'), 'extra access', 0)
    reserve = integer(workout.get('open_step_reserve_seconds'), 'open-step reserve', 0)
    total = integer(workout.get('planned_seconds'), 'planned total')
    require(total + access + reserve <= budget, 'time budget exceeded')
    steps = workout.get('steps')
    require(isinstance(steps, list) and len(steps) >= 3, 'need warmup, work and cooldown')
    roles = []
    durations = []
    for step in steps:
        require(isinstance(step, dict), 'invalid step')
        role = step.get('role')
        require(role in ('warmup', 'work', 'off', 'recovery', 'filler', 'cooldown'), 'invalid step role')
        roles.append(role)
        durations.append(integer(step.get('seconds'), 'step duration'))
        require(step.get('end') in ('time', 'lap'), 'invalid end condition')
        target = step.get('power_pct')
        require(isinstance(target, list) and len(target) == 2 and
                all(type(x) in (int, float) and math.isfinite(x) and x >= 0 for x in target)
                and target[0] <= target[1], 'invalid power target')
        if category in ('Recovery', 'Endurance'):
            require(target[1] <= (55 if category == 'Recovery' else 75), 'easy category contains hard power')
    require(roles[0] == 'warmup' and roles.count('warmup') == 1, 'exactly one initial warmup required')
    require(roles[-1] == 'cooldown' and roles.count('cooldown') == 1, 'exactly one final cooldown required')
    require('work' in roles, 'no main work')
    require(durations[0] == CATEGORIES[category]*60, 'warmup must be 10 min easy / 15 min hard')
    require(durations[-1] == 300, 'cooldown must be 5 min')
    require(sum(durations) == total, 'planned total mismatch')
    interval_work = CATEGORIES[category] == 15
    outdoor_intervals = environment == 'outdoor' and interval_work
    if environment == 'outdoor':
        require(preferences.get('outdoor_suitable') is True, 'outdoor suitability unknown')
    if category == 'Sprints':
        require(preferences.get('sprint_suitable') is True, 'sprint suitability unknown')
    limit = None
    if outdoor_intervals:
        limit = integer(preferences.get('max_effort_seconds'), 'outdoor effort limit')
        minimum_recovery = integer(preferences.get('min_recovery_seconds'), 'minimum recovery')
    # Consecutive work/off steps are a continuous block, even if targets change.
    continuous = 0
    for i, step in enumerate(steps):
        role = roles[i]
        expected_end = 'lap' if outdoor_intervals and role in ('warmup', 'recovery', 'cooldown') else 'time'
        require(step['end'] == expected_end, f'{role}: wrong end condition')
        if role == 'recovery':
            require(i > 0 and roles[i-1] in ('work', 'off') and i+1 < len(roles)
                    and roles[i+1] == 'work', 'recovery must separate work blocks')
            if outdoor_intervals:
                require(durations[i] >= minimum_recovery, 'recovery shorter than rider return time')
        if role == 'off':
            require(i > 0 and roles[i-1] == 'work', 'off must follow work')
        if role == 'filler':
            require(i == len(steps)-2 and roles[i-1] in ('work', 'off'), 'filler only before cooldown')
        if role in ('work', 'off'):
            continuous += durations[i]
            if limit is not None:
                require(continuous <= limit, 'continuous work block exceeds outdoor stretch')
        else:
            continuous = 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('draft', type=Path, help='JSON with workout and preferences objects')
    args = parser.parse_args()
    try:
        data = json.loads(args.draft.read_text())
        validate_prescription(data['workout'], data['preferences'])
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(1, f'Prescription validation failed: {exc}\n')
    print('Prescription timing, controls and explicit preferences validated')


if __name__ == '__main__':
    main()
