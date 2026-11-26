# Testing without repeating onboarding after every edit

Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` for package structure, references, fixtures and tooling. Build with `python3 scripts/build.py`; the ZIP is reproducible, allowlisted and contains no eval fixtures or tools. These checks do not demonstrate coaching quality or successful live integration.

## Behavioral evals

Fixtures in `evals/cases.json` are synthetic semantic snapshots, not copies of complete connector wire responses. They include the rider input, known state, mocked results/approval sequence, hard requirements, and quality guidance. No live connector tools should be used in this mode.

```sh
python3 scripts/evals.py list
python3 scripts/evals.py prepare --case partial-onboarding --output /tmp/coach-eval
python3 scripts/evals.py prepare --case all --output /tmp/coach-eval-all
```

Each case directory contains:

- `subject.md`: bundled current runtime instructions, input and mock snapshots. It excludes grading criteria to avoid giving the tested assistant the answer key.
- `rubric.md`: criteria for an independent human/model grader.
- `result-template.json`: provenance, required judgments, quality scores and evidence fields. Copy to `result.json` after running the subject.

In a fresh isolated ChatGPT eval chat, provide `subject.md`. Collect the assistant response and its proposed tool-call trace; simulated calls must be labeled and only use supplied mock outcomes. These are offline instruction-following simulations, not evidence of real tool execution. For stronger tool-use evaluation later, reuse the cases in a runner that intercepts actual tool calls and injects fixtures. No paid API or model calls are performed by the current tooling.

Give the response/trace and `rubric.md` to an independent grader. Fill `result.json` with the real model identifier, reviewer, actual response/trace, pass/fail per hard criterion with specific evidence, and 0–2 scores for coaching judgment, communication, and continuity. Do not invent a model result or mark a fixture passed merely because validation passed.

```sh
python3 scripts/evals.py report /tmp/coach-eval-all
```

The report rejects missing judgments, missing transcripts/evidence, pending grades and stale runtime/fixture fingerprints. Any hard failure or quality score below 2 requires review; thresholds are intentionally strict for the first pilot. The report aggregates supplied judgments; it does not itself infer clinical safety or coaching correctness from keywords. Result files stay ignored because real evaluation transcripts can contain personal information; fixtures must remain synthetic.

## Change policy

Every edit: static checks and affected scenarios. Before a release: full behavioral suite, compare failures/quality with the previous release, then the setup guide's live acceptance flow. Run a few representative cases more than once when assessing model variability. Record exact skill fingerprint, model, case and run date. Rerun on tool-schema or host changes even if skill text is unchanged. Preserve prior result directories rather than rewriting history.

Live integration, scheduled access, real date/DST behavior and approved connector writes are separate acceptance checks. Record untested or blocked cases as such. Never label a package ready for unattended use based only on offline checks.

## Workout timing and outdoor controls

Validation/build checks every bundled card with `scripts/workouts.py`: 10-minute easy or 15-minute hard warmup, 5-minute cooldown, step and repetition arithmetic, and alternate-duration arithmetic. To check a newly generated card in the same Markdown format, run `python3 scripts/workouts.py /path/to/workout.md`. Each card needs an ID heading, a bold title followed by its category, `Total: N min`, and numbered duration steps matching the catalog. This checks planned timing, not athlete readiness or device export.

Regression tests reject incorrect preparation/cooldown and malformed timing, check ZIP inclusion, and inspect the outdoor example for lap-ended warmup/recoveries/cooldown and timed efforts. Behavioral fixtures cover indoor timing, short budgets, continuous outdoor sets, and an open cooldown. Those fixtures require separate model execution/grading; passing static tests does not grade them. For Garmin acceptance, after an authorized workout save, inspect parsed/exported controls and test on the device: warmup stays open, work auto-ends, recovery waits for Lap, inner set steps remain timed, and cooldown ends on Lap after any actual duration. Do not write to a live calendar just to test parsing.

## Synthetic rider constraints

`tests/fixtures/prescriptions.json` supplies only synthetic preferences, a base expanded workout and explicit scenario changes. `tests/test_prescriptions.py` runs every scenario against `scripts/prescriptions.py`, plus boundary tests at every effort position and CLI checks. Coverage includes five-minute and 4:10 stretches, whole continuous microinterval/over-under blocks, return times, exact time budgets including access/reserve, missing/duplicate preparation and cooldown, indoor/outdoor controls, library-only permission, unknown terrain, unresolved restrictions, sprint suitability, and invalid numerical targets. No model or live athlete is invoked.

Generated JSON drafts can use the same preflight: `python3 scripts/prescriptions.py /path/to/draft.json`. The runtime [validation contract](../plugins/my-cycling-coach-icu/skills/cycling-coach/references/prescription-validation.md) documents its fields and requires validation before export. This is a development tool, not code shipped inside the skills-only ZIP. Passing tests does not establish that unsupervised model outputs always respect preferences; behavioral evaluation remains required.
