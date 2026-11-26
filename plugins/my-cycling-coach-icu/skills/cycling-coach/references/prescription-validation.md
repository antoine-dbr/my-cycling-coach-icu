# Validate generated workouts against rider constraints

Before showing or exporting a custom/adapted session, expand all repeats into ordered steps and validate the exact proposal against current rider preferences. These checks supplement the [selection guide](workout-selection.md) and [outdoor controls](outdoor-workouts.md). Never treat missing context as permission or invent a numerical terrain limit.

## Outdoor effort limits

A confirmed five-minute usable stretch permits at most 300 seconds of continuous work. Exactly five minutes fits; five minutes and one second does not. Apply the same rule to the rider's actual limit (for example, a 4:10 stretch is 250 seconds). Check every repetition, not only the first.

For 30/30s, over-unders and tempo waves, check the whole continuous set, including internal easy/off portions. Short steps do not make a long set fit a short stretch. Ten 30/30 pairs require ten uninterrupted minutes. A nine-minute over-under block does not fit a five-minute stretch even when every under/over portion is shorter. Do not insert lap presses within a continuous set to disguise this mismatch.

Choose shorter repetitions/sets that preserve the intended purpose, use a permitted indoor session, or propose easy riding/rest when no valid workout fits. Explain a stimulus change. Do not impose an outdoor stretch limit on an indoor workout. Between separate outdoor efforts, recovery must accommodate the rider-confirmed return/repositioning time and remain lap-ended. If the return takes a range of times, budget its upper end; actual lap-ended recovery may extend beyond that target.

## Checks for every proposal

- Exactly one initial warmup (10 min easy / 15 min hard) and one final 5-minute planned cooldown; retain them even under time pressure.
- Positive integer seconds for all steps, valid ordered power targets, and an exact planned duration sum. A recovery-only or endurance label cannot hide tempo/harder targets.
- Available time includes access riding not already counted and an explicit allowance for open outdoor steps. Do not promise that open steps will end by a fixed deadline.
- Honor allowed environments, library-only/custom preferences, unresolved restrictions, hard-work eligibility, and sprint/terrain suitability. Read live context before deciding these values; a validator is not a readiness assessment.
- Validate source identity. A bundled template ID is not a saved Intervals ID. A saved ID must come from the actual library; if its steps are changed, classify it as custom and honor custom-work permission.
- Correct timed versus lap-ended steps, including internal off portions and the final transition. Recovery separates work blocks; no extra recovery after the last block. Filler, if any, immediately precedes cooldown.

## Repository preflight interface

With repository tools available, use `python3 scripts/prescriptions.py /path/to/draft.json`. This is an offline validation artifact, not an Intervals API payload. Do not commit real rider data. The JSON has two objects:

- `workout`: `category` (one of the library categories), `environment` (`indoor`/`outdoor`), `source` (`custom`/`saved`), optional `library_id`, `planned_seconds`, `extra_access_seconds`, `open_step_reserve_seconds`, and expanded `steps`.
- Each step: `role` (`warmup`, `work`, `off`, `recovery`, `filler`, `cooldown`), positive integer `seconds`, `end` (`time`/`lap`), and a two-number `power_pct` range. Fixed targets repeat the number. Sprint targets here are nominal planning values only; the athlete-facing prescription remains effort/quality based. `off` means the timed easy portion inside a continuous set, never the recovery between sets.
- `preferences`: `allowed_environments`, `restrictions_resolved`, `hard_work_allowed`, `custom_allowed`, `allowed_library_ids`, `time_budget_seconds`, `outdoor_suitable`, `sprint_suitable`, `max_effort_seconds`, and `min_recovery_seconds`. The last two are required for outdoor hard sessions. All times are seconds; flags are explicit booleans. The minimum recovery is a coaching target, not a Garmin-enforced minimum.

Expand repeat counts before validation and retain every final off portion. Consecutive work/off steps count as one continuous block until a separate recovery. Keep targets and step counts identical when translating the validated draft to supported connector syntax; recheck after any edit.

The build also validates the Markdown library with `scripts/workouts.py`. Neither validator runs on a cloud host merely because the Markdown skill is installed. Without repository tools, perform the checks explicitly and disclose that automated preflight was not run. Deterministic synthetic tests verify rejection of invalid proposals; they do not prove a language model will always generate a valid one, assess medical fitness, or verify device export. Model behavioral evaluations and live integration tests remain separate.
