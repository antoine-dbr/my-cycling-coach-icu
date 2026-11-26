#!/usr/bin/env python3
"""Offline daily-handoff renderer and RPE write preflight. Never calls a service.

Development helpers, not a scheduler, connector client or model-behavior test.
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path
import re
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

ROOT = Path(__file__).resolve().parents[1]
ASSETS = Path('plugins/my-cycling-coach-icu/skills/cycling-coach/assets')


def render_handoff(timezone: str, local_time: str = '18:00', *,
                   exact: bool = False, root: Path = ROOT) -> str:
    """Render the actual Markdown template, preserving local-time/DST semantics."""
    if not isinstance(timezone, str) or not timezone:
        raise ValueError('confirmed IANA timezone required')
    try:
        ZoneInfo(timezone)
    except (ZoneInfoNotFoundError, ValueError):
        raise ValueError('unknown IANA timezone') from None
    if not isinstance(local_time, str) or not re.fullmatch(r'(?:[01]\d|2[0-3]):[0-5]\d', local_time):
        raise ValueError('local time must be HH:MM')
    setup = (root / ASSETS / 'daily-automation-setup.md').read_text()
    blocks = re.findall(r'```text\n(.*?)\n```', setup, re.S)
    if len(blocks) != 1:
        raise ValueError('expected one setup template')
    run = (root / ASSETS / 'daily-automation-prompt.md').read_text()
    heading, separator, body = run.partition('\n')
    if not separator or not heading.startswith('# ') or not body.strip():
        raise ValueError('missing recurring instructions')
    mode_line = ('Timing mode: flexible_schedule for an approximate time; '
                 'use exact_schedule if I requested an exact time.')
    replacements = {
        '[chosen local time]': local_time,
        '[confirmed IANA timezone]': timezone,
        '[chosen hour]': str(int(local_time[:2])),
        '[chosen minute]': str(int(local_time[3:])),
        mode_line: 'Timing mode: ' + ('exact_schedule' if exact else 'flexible_schedule'),
        '[Insert the full self-contained daily run instructions here.]': body.strip(),
    }
    rendered = blocks[0]
    for marker, value in replacements.items():
        if rendered.count(marker) != 1:
            raise ValueError('missing or duplicate template marker: ' + marker)
        rendered = rendered.replace(marker, value)
    if exact:
        rendered = rendered.replace('Schedule: daily around ', 'Schedule: daily at ', 1)
    if re.search(r'\[(?:chosen|confirmed|Insert)\b', rendered):
        raise ValueError('unresolved setup marker')
    return rendered + '\n'


def _valid_rpe(value) -> bool:
    return type(value) in (int, float) and 1 <= value <= 10 and math.isfinite(value)


def prepare_rpe_update(activity_id: str, reported_rpe, records: list[dict]) -> dict | None:
    """Preflight a uniquely resolved fresh read and explicit rating, without writing.

    Returns only activity_id/rpe for a draft; caller supplies analytics metadata
    and follows live authorization. Conflicts require reconciliation, not a flag
    that silently authorizes overwrite. Equal values are a no-op.
    """
    if not isinstance(activity_id, str) or not activity_id.strip():
        raise ValueError('activity ID required')
    if not _valid_rpe(reported_rpe):
        raise ValueError('reported RPE must be a finite number from 1 to 10')
    if not isinstance(records, list) or not all(isinstance(r, dict) for r in records):
        raise ValueError('expected activity records')
    matches = [r for r in records if r.get('id') == activity_id]
    if len(matches) != 1:
        raise ValueError('activity must resolve uniquely by ID')
    record = matches[0]
    if 'rpe' not in record:
        raise ValueError('current RPE unavailable; read activity detail')
    current = record['rpe']
    if current is not None:
        if not _valid_rpe(current) or current != reported_rpe:
            raise ValueError('existing RPE conflict; reconcile before write')
        return None
    return {'activity_id': activity_id, 'rpe': reported_rpe}


def verify_rpe_readback(draft: dict, record: dict) -> bool:
    """A success acknowledgement alone does not verify activity persistence."""
    return (isinstance(draft, dict) and isinstance(record, dict)
            and isinstance(draft.get('activity_id'), str)
            and bool(draft['activity_id'].strip())
            and _valid_rpe(draft.get('rpe')) and _valid_rpe(record.get('rpe'))
            and record.get('id') == draft['activity_id']
            and record['rpe'] == draft['rpe'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--timezone', required=True)
    parser.add_argument('--time', default='18:00')
    parser.add_argument('--exact', action='store_true')
    args = parser.parse_args()
    try:
        print(render_handoff(args.timezone, args.time, exact=args.exact), end='')
    except (ValueError, OSError) as exc:
        parser.exit(1, f'Handoff failed: {exc}\n')
