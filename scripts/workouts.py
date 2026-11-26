#!/usr/bin/env python3
"""Validate planned timing of catalog-format Markdown workouts (not device exports)."""
from __future__ import annotations

from pathlib import Path
import re
import sys

CATEGORIES = {'Recovery': 10, 'Endurance': 10, 'Tempo': 15, 'Sweet spot': 15,
              'Threshold': 15, 'VO2 max': 15, 'Sprints': 15}
STEP = re.compile(r'^(\d+)\. (\d+) min(?: (\d+) sec)? — (.+)$', re.M)


def validate_workouts(text: str) -> list[str]:
    cards = [part for part in text.split('\n## ')
             if re.search(r'^Total:|^\*\*.+\*\* — ', part, re.M)]
    if not cards:
        raise ValueError('No workout cards with Total found')
    seen = set()
    for card in cards:
        name = card.splitlines()[0]

        def require(ok: bool, message: str) -> None:
            if not ok:
                raise ValueError(f'{name}: {message}')

        require(name not in seen, 'duplicate workout ID')
        seen.add(name)
        category = re.search(r'^\*\*.+\*\* — (.+)$', card, re.M)
        require(category is not None and category[1] in CATEGORIES, 'missing/unknown category')
        total = re.search(r'^Total: (\d+) min$', card, re.M)
        require(total is not None, 'missing/invalid planned total')
        require(len(re.findall(r'^Total:', card, re.M)) == 1, 'duplicate planned total')
        steps = STEP.findall(card)
        require(len(steps) >= 3, 'need warmup, main work and cooldown')
        require(len(steps) == len(re.findall(r'^\d+\. ', card, re.M)), 'unparsed workout step')
        require([int(n) for n,_,_,_ in steps] == list(range(1,len(steps)+1)), 'step numbering')
        require(all(int(s or 0) < 60 for _,_,s,_ in steps), 'seconds must be below 60')
        seconds = [int(m)*60+int(s or 0) for _,m,s,_ in steps]
        require(all(t > 0 for t in seconds), 'step durations must be positive')
        require(steps[0][3].startswith('Warm up'), 'first step must be warmup')
        require(steps[-1][3].startswith('Cool down'), 'last step must be cooldown')
        require(sum(body.startswith('Warm up') for _,_,_,body in steps) == 1,
                'duplicate warmup')
        require(sum(body.startswith('Cool down') for _,_,_,body in steps) == 1,
                'duplicate cooldown')
        require(seconds[0] == CATEGORIES[category[1]]*60, 'warmup must be 10 min easy / 15 min hard')
        require(seconds[-1] == 300, 'cooldown must be 5 min')
        require(sum(seconds) == int(total[1])*60, 'planned duration sum mismatch')
        for duration,(_,_,_,body) in zip(seconds,steps):
            terms = re.findall(r'(\d+) × (\d+) (min|sec)',body)
            if terms:
                require(all(int(n) > 0 and int(t) > 0 for n,t,_ in terms),
                        'repetitions and durations must be positive')
                computed = sum(int(n)*int(t)*(60 if unit=='min' else 1) for n,t,unit in terms)
                require(computed == duration, 'repetition/recovery sum mismatch')
            variant = re.search(r'For the (\d+)-minute variant, make this step (\d+) min',body)
            if variant:
                require(sum(seconds)-duration+int(variant[2])*60 == int(variant[1])*60,
                        'variant duration sum mismatch')
    return sorted(seen)


if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('Usage: python3 scripts/workouts.py PATH_TO_GENERATED_MARKDOWN')
        ids = validate_workouts(Path(sys.argv[1]).read_text())
        print(f'Validated planned timing for {len(ids)} workout(s)')
    except (ValueError,OSError) as exc:
        print(f'Workout validation failed: {exc}', file=sys.stderr)
        sys.exit(1)
