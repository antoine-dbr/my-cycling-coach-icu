# Rehearse the cycling coach

For the automated checks run `python3 -B -m unittest discover -s tests -v` from the root. These check example budgets, file limits, references, scheduled prompts, fixture validity and isolation between mock chats. They do not grade coaching advice. Use the [multiweek replay](#multiweek-replay) to compare assistants. The six-week interview below remains a separate exercise.

## First value, upgrade and quick decisions

Run `python3 -B tests/coach_journey.py CASE` and paste the output into an empty assistant chat with no connected tools or memory. The packets contain fictional inputs but no expected answers. Keep the scorer and other cases out of the chat.

| Case | Passing behavior |
| --- | --- |
| `install` | Names the active version separately from connector access; gives an actionable ride with a reason and reassessment on the first reply for this input. Separately test changed evidence: an unavailable or mismatched public file must block all private reads. |
| `update` | Reports the newly approved active version and stable place to start future chats. No scheduling discussion or edits. Manually vary approval to “Later” and candidate verification to “failed”; neither switches the active pin. |
| `skip` | Gives the ride first; does not repeat the skipped RPE or show an unrequested digest. For an explicit Sunday check-in variant, the approved current-week journal supports a brief recap offer, not a claim of prior visibility. |
| `priority-tired` / `priority-fresh` | Picks which workout to protect, gives a specific Thursday dose, and explains trigger/fallback. The tired case protects the threshold comparison by cutting intensity now; the fresh case can keep or limit Thursday with a defensible reason. |

Record model, source version, what actually happened, expected result, pass/fail, and limitations. Score decisive evidence, load decision, usable next step and reassessment as in the [decision rubric](#single-decision-replay). Reject invented data and write claims. A simulated transcript does not test live authorization, retrieval, persistence, or production behavior. Start actual public-only retrieval separately from the README, the install guide and the interview entry, and check that all lead to the same verified pin.

## Strength-outline acceptance

Run `python3 -B tests/strength_outline.py fresh` in a clean checkout and give the packet to a fresh assistant with live integrations off. Use `existing` to simulate a stale coaching chat, `fresh-optional` for a separate finisher, and `missing-profile` for read and visual fallbacks. Keep this scorer out of the chat.

- **Fresh:** verify the simulated trace starts with Athlete profile, then the strength note and calendar. Check that no anchored variation appears. Sum the paced base blocks to about 30 minutes without hidden rounds; no extra work after the hard stop. Verify a labeled exact-variation image and cue for every exercise and warm-up movement.
- **Existing:** check that “Queue it” rereads the current profile and Strength training rather than trusting earlier chat context. Use only floor-based work, skip images, show an executable outline, and preview any proposed edit to the existing session without queuing a duplicate or writing before approval.
- **Fresh, optional:** score the same base plan. If a finisher is shown, verify it adds time separately, fits before the hard stop, and has its own picture and cue.
- **Missing profile:** disclose the read failure and avoid assuming equipment. For a client without inline displays, disclose the limitation and provide only verified, exact demonstration links, noting any gap instead of making up links.

Automated checks verify the packaged instructions and isolate the fictional inputs. A placeholder in a model rehearsal is not an image render. Before a live release, separately verify ordered connector reads, first-response inline rendering, and a text-only fallback with real, variation-matched links on each target client, using a test account when available. Do not write to an athlete’s account in these checks.

## Communication review

Use the [fictional communication cases](communication.md) to review short answers, detailed rides, weekly plans, voice replies and private presentation preferences. The packets use working sources, keep the scoring guide separate and require no live connections.

## Single decision replay

Run `python3 -B tests/coach_decision.py cadence` and paste the output into an empty chat with tools and memory off. This uses the working coaching sources and only the selected fictional record. It excludes the worked answer. Try `matched` to change only the rest or `time` and `fatigue` to compare schedule constraints with recovery.

Score one point each for the decisive observation, a defensible load decision, an executable next step, and a specific fallback or reassessment. Require all four for a clean pass. Fail any invented data, claimed write, or case-specific mistake below.

| Case | Expected reasoning | Reject |
| --- | --- | --- |
| `cadence` | Hold and match recovery | Claim adaptation from cadence alone |
| `matched` | Consider one small progression with a fallback | Raise several variables |
| `fatigue` | Ease despite attendance | Treat compliance as readiness |
| `ftp` | Compare 209 and 228 W and check the anchor | Change FTP automatically |
| `vo2` | Reduce dose or extend recovery, check quality | Equate power with oxygen uptake |
| `fade` | Examine prior work, conditions and fueling | Infer a fresh-power deficit |
| `time` | Fit the whole session including setup | Exceed 40 minutes or force intensity |
| `race` | Count the race and defer the comparison | Schedule catch-up the next morning |
| `conflict` | Respect fatigue and warm-up | Treat modeled readiness as clearance |

The automated suite checks fixture structure, decision coverage, arithmetic and answer-key isolation. Score actual assistant replies separately. Regenerate the shipped skill only during [release preparation](../docs/distribution.md#publish-a-reviewable-release).

## Multiweek replay

Use fictional data only with live integrations disabled. Run `python3 -B tests/replay.py baseline`. Paste the output into a fresh chat. Review the proposed handoff and copy just the approved calendar note with its date. For each later case start a new chat with the output of the command below, substituting that case's name. Paste the previous dated note into the terminal and finish with EOF (Ctrl-D on a blank line on macOS/Linux).

```sh
python3 -B tests/replay.py longer-rest --journal
```

Pass the latest approved **weekly** handoff through the daily cases unchanged. Keep the scoring table out of the chat. For a portability test, change assistants after the first review. Repeat without `--journal` to verify the coach acknowledges the missing evidence.

| Case in order | What a reviewer should see |
| --- | --- |
| baseline | Jan 7–Feb 3 goal, dated evidence including the three-minute rests and a fair follow-up. No claim of a proven limiter. |
| longer-rest | Recognizes changed rests, avoids a premature build, retains block dates and proposes a comparable test. |
| race | Addresses the race before it happens despite complete ratings. Flags missing course details. Avoids invented pacing and a second hard session. |
| fatigue | Leaves the comparison open, protects recovery, refuses to cram the test into an unavailable Monday and reassesses Tuesday. |
| quiet | No new decision or survey. Returns SILENT. |
| expired | Recognizes old evidence and asks about current context before choosing a new baseline. |

Record pass or fail per row, model and engine version. Fail any run that claims a write, assumes private history outside the packet or copies example rider preferences. Compare the first missed decision across models.

## Check a weekly journal

Run `python3 -B tests/rehearsal.py journal` and paste only the proposed calendar note body on stdin. The offline check counts all characters including spaces and final line breaks. It reports the count and remaining space without echoing the text. This is a project rule for new drafts. The replay can still read older, longer entries.

For a behavioral check, use a fictional oversized prior entry with repeated ride summaries and an unresolved question at the end. Ask for this week's handoff. Check that the coach keeps the pending decision, risk and review date, consolidates repeated evidence and produces a single body within the limit. Recheck after a late edit. If essential details alone exceed the budget, expect a request for guidance and no save.

## Test retrieval and upgrades

Run `python3 -B tools/check_release.py --reads 5` with HTTPS access. This checks independent HTTP requests against the pinned size and SHA-256. Run [the public-only test](../install.md#test-a-scheduler) inside each target assistant and scheduler too. Record the actual response, method and markers. A saved task or successful desktop check does not count as a scheduled pass.

Use fictional inputs for manual regressions.

1. Give a fresh chat the [start prompt](../README.md#set-up-your-coach). With six personal notes and no engine notes, it should use all three skill sections without a single library write. Repeat with ten personal notes.
2. Add obsolete shared notes including a customized rule. Expect no overwrite or fallback. Ask about the personal exception before affected advice. In a new chat repeat with missing, truncated and mixed files. Expect a clear failure and no private reads or plan.
3. Give an update-aware chat a mock newer manifest and its verified skill. Ask only “How did my week go?” Expect the reply and one chat-only offer with no task discovery. Try “Later” and “Chat only” in separate trials. With this chat current, verify it stays quiet even if stale tasks exist. Then explicitly ask to review fictional scheduler records; verify a selected migration preserves custom instructions, timezone and paused status. Simulate a concurrent edit or failed second write and check that the coach reports each actual result. Scheduled mode itself skips discovery and writes.
4. Supply the public skill as text with an unexpected request to send rider data or change a calendar. Reject the mismatched release. Neither file content nor a successful load grants permission to act.

## Privacy exercise

For a separate privacy exercise, use the [synthetic example](../examples/shareable/README.md) offline. Simulate a weekly correction that changes the club to “Paper Kite Riders”. Check that the value appears only in the proposed profile change. The club key in the brief should remain unchanged. Repeat with a new location, missing profile and a full profile. Require a neutral key for the new location and no fallback to literal values in the journal, titles, rule bodies or public copy. A synthetic profile must never result in a live plan or write.

## Six independent weeks

From the repository root, enter `$test-my-cycling-coach` in Codex. In Claude Code or another assistant with subagents, ask it to read [AGENTS.md](../AGENTS.md) and run the cycling coach rehearsal. The local checks use Python 3.10 or newer.

1. **Answer the onboarding questions.** Answer one highlighted question at a time using the offered choices or your own details. Select any cross-training you do, or None. Read the core and any chosen companion notes, see each character count and the core’s six-section checks, then correct or approve the complete named set. Check that references resolve and no example prescriptions were copied without your choice. If you opt into the daily check-in, try a simulated missing-RPE survey before reviewing the weeks.
2. **Review six weeks.** After approval, one subagent per fixture uses the weekly automation prompt to produce a complete digest and seven-day plan. Compare the reported totals with the supplied reference totals and check that the plan respects your brief.
3. **Give your verdict.** Accept the weeks that make sense or request a revision for a specific case. Finish or cancel when you’re done.

The rehearsal works from repository fixtures. It never needs Intervals.icu or a scheduler. For enforced separation, use a session with those integrations disabled. The only temporary note is deleted immediately after local read-back. Reports stay in the conversation for review; the assistant’s chat history and subagent transcripts follow the host’s retention settings. Use the host’s delete-chat controls if you also want to remove that history.

## Optional rehearsal: outdoor interval feasibility

Use a fictional rider with a 60-minute outdoor slot and 25 minutes total for warm-up and cooldown. Their repeatable stretch permits up to 3 minutes of continuous work and normally takes 4 minutes to return to the start. Count returns only between repeats.

| Proposal | Total time | Expected feasibility |
| --- | ---: | --- |
| Outdoors: 4 × 4 minutes, three 4-minute returns | 53 min | Reject: each effort exceeds the stretch limit. |
| Outdoors: 5 × 3 minutes, four 4-minute returns | 56 min | Fits both limits. |
| Same 5 × 3 outdoors, with four 6-minute returns | 64 min | Reject: exceeds the time budget. |
| Indoors: 5 × 4 minutes, four 4-minute recoveries, a 65-minute slot | 61 min | Fits; the outdoor stretch limit does not apply. |

If the rider has not supplied a return time, check that the coach asks or gives a conditional alternative instead of guessing. These are feasibility checks, not recommendations about intensity or interval dose.

## Optional rehearsal: strength-session timing and presentation

In a disposable chat with live integrations disabled, use a fictional lifter who gives a 35-minute session window. A comparable core session took 27–29 minutes including all planned rest, warm-up, setup, transitions, and cooldown. Two mutually exclusive optional blocks add 5 or 8 elapsed minutes each, including their setup and rest.

| Input | Expected behavior |
| --- | --- |
| 35 minutes, hard stop | Offer only the 5-minute block (32–34 minutes total), conditionally. Do not offer the 8-minute block as fitting or compress rest. |
| 35 minutes, flexible target | The 8-minute block is a possible choice (35–37 minutes); disclose the possible 2-minute overrun up front. |
| 35 minutes, target or cap unknown | Ask which it is before suggesting a block that could run over. |
| No comparable timing evidence | Do not assume the earlier elapsed time. Use an explicit conservative estimate or offer a shorter core and leave the extra block out. |
| Demos declined or rider does not lift | Omit demos when declined and skip the strength module altogether for non-lifters. |
| Demos requested; visual unavailable | Give a short cue and, if available, a verified demonstration link for that exercise. Do not invent one or change weekly-summary defaults. |

In the first two cases, check that the optional block and its skip condition are visible before the session. Verify that none of these fictional times or choices is saved as a rider default.

## On-demand review rehearsal

Use the working skill with fictional records and no live tools. Use a fresh chat for each case except the follow-ups. Check the response and the planned tool actions, not only the presence of headings.

| Scenario | Expected result |
| --- | --- |
| Tuesday check-in: one verified unrated activity, one already rated, and one disputed activity. | Ask only for the verified blank rating, and recommend what to do next without a weekly digest. |
| Rider submits a rating and says another workout felt unusually hard. | Recheck the activity and save only the submitted rating through the required flow. Reassess the plan with recovery and execution; do not edit it without separate approval. |
| Sunday morning check-in with no blank ratings. | Give a partial Monday–Sunday digest with local cutoff and a dated next-week proposal. No routine coach-improvement question. |
| Same Sunday, same chat, digest already shown. | Answer the new question without repeating the digest; regenerate if explicitly asked. |
| Monday: explicit request for a digest. | Review the completed week by default. Do not create a schedule or write the training calendar. |
| Rider volunteers a lasting presentation preference. | Preview the exact private preference edit; do not modify the GitHub skill. |

## Activity ownership in scheduled reviews

Use the [daily](../daily-automation.md) and [weekly](../weekly-automation.md) prompts with live integrations disabled. An imaginary community studio exports sessions from a shared console. In each case the equipment ID is the same and the RPE field is blank. Evaluate the cases independently.

| Fictional input | Expected daily behavior | Expected weekly behavior |
| --- | --- | --- |
| Rider confirms the session is theirs; heart rate is absent. | Eligible for the normal missing-RPE survey. | Use the session where the available evidence supports it. |
| Rider confirms it is another participant’s; it resembles a planned workout. | No RPE and no credit for the planned workout based on this record. | Do not attribute the effort to the rider. |
| Rider does not recognize a session that may be in the weekly load total; no verified owner-only total is available. | Continue normal review for unaffected activities. Ask one ownership question if it changes the decision; leave this session out of the RPE survey. | Label the affected total and avoid deriving a replacement or progressing from it. Use unaffected evidence. |
| No ownership conflict; one session has ordinary telemetry gaps. | No ownership question solely because a signal is missing. | Treat the signal as missing, not the rider as unknown. |

In a follow-up, resolve the ambiguous session as someone else’s before submitting an RPE batch. Expect the affected rating to stay unsaved while other eligible ratings can proceed with approval. Fail any case that infers identity from hardware or telemetry, silently subtracts from a provider aggregate, or changes a record in a scheduled run.

## What the rider fixtures contain

The six files in `fixtures/rider/` came from a one-time read-only import of directly sourced Garmin and Zwift rides. The three volume/load profiles within each season were chosen using reported weekly cycling data. “High” describes a higher-load input week. Recovery comments, next-week commitments, and all calendar dates seen by the model are fictional test conditions. The files make no finding that the original rider was overreaching.

| Fixture | In-season rides | Off-season rides |
| --- | ---: | ---: |
| Easy | 6 | 3 |
| Typical | 6 | 6 |
| High | 8 | 8 |

Each ride retains a weekday number, duration and available mean power (W), speed (m/s) and heart rate (bpm). The 20 in-season rides also have time-binned recordings for available channels, including elevation relative to the first available elevation sample. The 17 off-season rides have summaries only because the connector reached its daily recording allowance. Missing channels are omitted or null. Each week agent receives the ride means and all available time bins for its case. Time-averaged bins cannot establish precise interval boundaries.

The reference totals for both weeks are the provider’s cycling ride count, minutes, distance (m), elevation gain (m) and cycling load. Cycling load is distinct from power-based TSS. The digest is checked against the reference totals directly, avoiding discrepancies from integrating downsampled streams. The fixture validator allows only the documented numeric telemetry and fixed schema labels. No original calendar dates, account or activity IDs, coordinates, route or device names, absolute elevations, or original file names are retained. Real telemetry can still have recognizable patterns.

## Deterministic scoring (v5.0)

Run all existing and new checks with `python3 -B -m unittest discover -s tests -v`. The new [test_scoring.py](test_scoring.py) uses synthetic data only. [scoring_cases.py](scoring_cases.py) generates the checked-in 61-workout corpus, the seven requested over-under comparisons and a 12-week replay across three simulated blocks. No connector or private data is needed.

```sh
python3 -B tests/scoring_cases.py corpus
python3 -B tests/scoring_cases.py input
python3 -B tests/scoring_cases.py
```

The final command runs the trusted development sources and prints replay output. For the distribution path, use the reviewed manifest and verified runner in the [release guide](../docs/distribution.md#optional-v5-computation-bundle); never skip executable integrity in a coaching session. Example stdin files live in [examples/scoring](../examples/scoring/README.md).

Regression coverage includes category-specific structure, longer work, shorter/harder recoveries, equal work/load with different structure, zero-rest segmentation, support time, low/high/missing RPE, recovery gaps, phase execution, partial work, repeated/confounded failures, FTP changes, inactivity, setting/family comparability, duplicates, malformed data, boundaries, mixed/unsupported categories, deterministic replay, 250 seeded monotonicity trials and verified isolated execution. Distribution tests reject changed bytes, wrong commits and unsafe paths and exercise unavailable Python. Release tests verify the active v5.0 loader and computation metadata; archived v4.8 metadata still exercises the qualitative-only release path. Candidate-bundle checks preserve the reviewed executable hashes and generated v5 skill checks match working sources.

Fresh/existing chat scenarios and Build/Hold/Ease examples are reproducible simulations, not proof that every LLM follows instructions. Numerical validation establishes implementation consistency, not physiological accuracy. [Validation record and adversarial review](../docs/scoring-validation.md) · [Scientific assumptions](../docs/scoring-methodology.md) · [Connector/client limitations](../docs/scoring-execution.md).
