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
