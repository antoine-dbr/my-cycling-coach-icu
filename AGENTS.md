# Testing the cycling coach

Start the rehearsal only when requested. Open this repository in Codex and enter `$test-my-cycling-coach`. In Claude Code or another assistant with repository access and subagents, ask: “Read AGENTS.md and run the cycling coach rehearsal.” Both routes follow the same [rehearsal instructions](tests/rehearsal.md).

1. Interview the rider one question at a time. Check the core’s six sections and the 5,999-character limit per note, show the complete named set, and wait for the rider to approve it.
2. If the rider selects the daily check-in, simulate its missing-RPE survey. Then delegate one scrubbed fixture week to each of six subagents. Collect a digest and a dated seven-day plan from each.
3. Present the reports with their reference totals. The rider decides which plans work and which need revision.

Use Python 3.10 or newer and the local fixtures only. Keep Intervals.icu, calendars and schedulers disconnected from the rehearsal. The note helper discards its temporary file after read-back. Keep the generated reports in the chat for review.

For a quick check of the local helpers from the repository root:

```sh
python3 -B tests/rehearsal.py brief < examples/coaching-brief.md
python3 -B tests/rehearsal.py weeks
```

The first command validates and reads back the core example brief. Companion notes do not require six sections; count each body separately and verify references as described in the rehearsal instructions. The second lists the six week names. See the [fixture guide](tests/README.md) for the data available to each subagent.

## Release notes

Add an entry under Unreleased in [CHANGELOG.md](CHANGELOG.md) for each rider-visible change. When publishing, move those entries to the dated version and record upgrade steps, checks run, and anything not verified. Do not publish private rider details in notes or test cases.
