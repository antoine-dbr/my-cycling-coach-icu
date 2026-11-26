# Outdoor interval execution on Garmin

Use this guide with the [selection rules](workout-selection.md) and [workout library](../assets/workout-library.md). It specifies generated outdoor interval workouts. Indoor workouts retain timed transitions. These are package rules, not evidence of device delivery or changes to the rider's saved profile/settings.

## Planned time and actual time

Warmup planning target: 10 minutes for easy recovery/endurance, 15 minutes for hard work (tempo, sweet spot, threshold, VO2 max and sprints). Cooldown planning target: always 5 minutes. Include these targets when calculating the planned total. On outdoor interval workouts, warmup and cooldown are open steps that end on Lap: the rider warms up for the target time and until positioned safely, then presses Lap to start work. The rider cools down for the 5-minute target and may continue for 10 minutes or longer before pressing Lap to finish the workout step. Finishing a workout is not necessarily stopping/saving the Garmin activity.

Between hard repetitions or sets, prescribe a recovery target duration and easy power, but end recovery on Lap, not automatically when its planning duration expires. The rider recovers for the target time, reaches the next suitable start point, then presses Lap. A lap-ended duration is a planning estimate, not a device-enforced minimum, countdown-plus-lock or automatic timeout. Do not claim the device requires both elapsed time and a lap press. Work intervals end on their timer without another press.

Allow extra real-world time for open steps. Report outdoor duration as a planned estimate, not a guaranteed end time; when the rider has a strict deadline, leave suitable slack or reduce complete work blocks. Count access riding once: if it supplies the warmup/cooldown, do not also add it as separate travel time. Do not shorten preparation or rush recoveries to recover time lost outdoors.

## What gets a lap press

| Step | Planned duration | End condition |
|---|---|---|
| Warmup | 10 min easy / 15 min hard | Lap press starts the first repetition or set |
| Standalone work repetition, including a sprint | Prescribed work duration | Timer |
| Recovery between repetitions or sets | Prescribed recovery duration | Lap press starts the next repetition or set |
| Internal 30/30 on and off portions | 30 sec each | Timer for both portions |
| Internal over-under or tempo-wave portions | Prescribed portion duration | Timer; no press between portions |
| Optional easy filler before cooldown | Explicit filler duration | Timer |
| Cooldown | 5 min | Lap press ends the final workout step |

A set is a complete continuous block: all ten on/off pairs, all under/over cycles, or all tempo-wave cycles. Preserve the final off portion of a 30/30 set; the separate between-set recovery is additional. For sprint sets, each sprint is a standalone timed effort with lap-ended recovery between sprints and the longer lap-ended recovery between sets. Do not add a recovery after the final repetition merely because a repeat construct would do so. The final effort transitions automatically to filler if present, otherwise directly to the open cooldown.

## Intervals.icu syntax

The official [workout-builder guide](https://forum.intervals.icu/t/workout-builder/1163/149) documents `Press lap` on a step with a nominal duration and target. The duration contributes to planning, but the step stays open on Garmin until Lap. Use that marker only on the steps identified above, never on timed work or timed portions inside a continuous set.

Example: outdoor threshold introduction with filler removed, planned 44 minutes (15 + 18 work + 6 recovery + 5). This is a generic syntax example, not a saved workout or personalized prescription.

```text
- Warmup Press lap when ready 15m 50-75%
- Threshold 6m 95-100%
- Recovery Press lap when ready 3m 50%
- Threshold 6m 95-100%
- Recovery Press lap when ready 3m 50%
- Threshold 6m 95-100%
- Cooldown Press lap to finish 5m 45%
```

An equivalent indoor workout uses the same durations and targets without any `Press lap` marker. For over-unders/30-30s, timed inner portions have no marker; only the warmup, between-set recoveries and final cooldown have one. Do not export Garmin-specific control to Zwift as if both platforms supported it identically.

## Required generation checks

Before previewing or writing any generated/adapted workout, verify:

1. Classify the complete session as easy or hard; any tempo-or-harder work makes the session hard. Confirm the first step is exactly 10 or 15 planned minutes accordingly, and the last step is exactly 5 planned minutes. For outdoor lap-ended steps those numbers are targets, not limits on actual elapsed time.
2. Add every work, off, between-repeat, between-set and filler duration, plus warmup/cooldown. Check seconds as well as minutes. Check every variant independently.
3. For outdoor intervals, check that warmup, recoveries between separate efforts/sets and cooldown carry lap-end controls; work and all internal portions of continuous sets stay timed. For indoor workouts all transitions stay timed.
4. Check the final transition: no accidental extra repetition recovery or omitted final 30/30 off. Preserve the requested stimulus and confirm suitable terrain.
5. Show the planned total and outdoor variability. Inspect supported exported step controls when available. A connector text preview does not parse the workout or prove Garmin behavior; after an authorized save, inspect returned parsed steps, and verify device behavior separately before claiming it tested. Do not save a workout merely to test parsing.

Repository builds validate every bundled card's timing. With repository tools, run `python3 scripts/workouts.py PATH_TO_GENERATED_MARKDOWN` on generated cards in the catalog format before export. On hosts without these tools, perform the same checks explicitly and do not claim automated tests ran. This validator checks planned timing; it is not a Garmin FIT parser or device simulator.

Before preview/export, apply the [prescription validation checks](prescription-validation.md), including rider-specific continuous effort limits and return times. Use repository preflight when available; never claim it ran on a host without those tools.
