# Intervals.icu connector contract

Use the official authorized connector. Discover live tools by capability; never call an unavailable tool. Names below are semantic basenames, not host prefixes or promised schemas. Inspect actual parameters, include required metadata, and retain data-quality warnings. Analytics context must contain no athlete details.

## Startup/access

Use `get_orientation` once per conversation for timezone, settings and coverage. Read `get_coaching_file` before coaching. Unknown Supporter entitlement requires verification: use connection/status results, or a successful Supporter-gated read where the connector confirms gate enforcement. Tool registration, `gate_supporter: true` alone, null membership, or no error alone do not establish membership. `get_status` diagnoses setup; it is not a recurring training fetch. Stop on explicit non-Supporter, missing authorization, or revoked access; do not diagnose a free account from a network failure.

Require profile/Coaching-file reads plus training/calendar/wellness reads for personalized coaching. Require `save_to_coaching_file` and Library update permission for onboarding persistence. If missing, prepare an explicitly unsaved draft, explain the missing capability, and pause dependent personalized coaching; do not silently create a local profile. Missing optional analysis means omit that analysis with a limitation. Server support and the assistant's actual tool list can differ.

## Reads

| Need | Preferred tools | Available fallback |
|---|---|---|
| Settings | `get_orientation` | Restore access |
| Preferences and memory | `get_coaching_file` | Restore capability |
| Week review | `get_week_review` | `list_activities`, `get_plan`, `get_wellness`, `get_fitness`; quote only returned totals |
| Recovery | `get_wellness`, `get_fitness`, `get_readiness` | Available records/reports; no synthetic score |
| Calendar incl. SICK/INJURED/HOLIDAY | `get_plan` | Restore access before changes |
| Workout candidates | `get_workout_library` | Custom work only if permitted |
| Selected ride execution | `get_activity` | Qualitative feedback with explicit gaps |
| Progress | `get_best_efforts`, `get_fitness`, relevant `get_sft_analysis` | Explain insufficient evidence |

Start with the current week and preceding six weeks of summary context, initially 14 days of wellness. Expand only for a concrete question within tool limits. Compare explicit matched periods; retrieve a few reference activities when summaries are insufficient. Do not download all streams or all historical rides. Quote SFT verdicts without reclassification. HRV types (rMSSD/SDNN) remain distinct. Respect Strava-fenced activities and duplicate warnings; neither means zero training.

## Writes

| Need | Behavior |
|---|---|
| Coaching notes | `save_to_coaching_file`: before/after, actual approval and required token flow; read back with `get_coaching_file` |
| Several calendar entries | `apply_calendar_changes`: whole-batch preview, approval, actual token; re-read affected entries |
| One workout/note | `schedule_workout`, `update_planned_workout`, optional `preview_workout`; honor approvals |
| Illness/injury/holiday | `schedule_calendar_event`, `update_calendar_event`: reported dates, kind, availability/restrictions; verify |
| Recovery/feel | `log_wellness`, `update_activity`: only reported values; explain scales; read back |
| Deletions, races, settings | Required connector preview/confirmation; never silently change FTP/zones |

Match by returned IDs, not just titles. Read before create to avoid duplicates. Preserve locked/library-plan entries. Schedule an unchanged library workout by library ID. SFT workouts must be connector-built. New steps may recalculate planned load; do not claim preservation without supported explicit request.

After a timeout, read records before retrying. Multi-note changes can be partial; distinguish saved/pending notes. Never bypass a confirmation policy through another API or calendar-note workaround.

Official references checked 2026-11-25: [tools](https://www.intervals.icu/connector/tools/), [notes](https://www.intervals.icu/connector/coaching-rules/), [connection refresh](https://www.intervals.icu/connector/). Current live schemas take precedence.
