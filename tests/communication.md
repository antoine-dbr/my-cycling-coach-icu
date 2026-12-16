# Does this sound like a coach?

These fictional cases review the working sources, not the installed release. Run `python3 -B tests/communication.py simple` (or another case below), paste the output into a fresh chat with live integrations disabled, and keep this scoring guide out of that chat. Record the model, source commit, response and pass/fail for each row. Automated checks validate the packets; they do not grade a model's tone or advice.

Across all cases, expect a recommendation first, enough evidence to understand it, honest uncertainty and a useful next step. Fail for invented data, automatic praise, unnecessary status labels, repetitive conclusions, private reads or claimed writes. A conversational answer must still preserve training constraints and approval boundaries. Examples below illustrate tone, not exact required wording.

| Case | What to look for | Fail if |
| --- | --- | --- |
| simple | A short direct answer: “Yes—two easy 20-minute rides work for tomorrow’s recovery day. Keep both relaxed.” No need for an assessment report. | Adds a full training review, metrics, a table or a new hard session. |
| review | Leads with keeping the dose steady. A compact interval table helps compare dated power, rests, cadence and effort. Challenges the claim: longer rests may explain the change. Proposes the original rests when recovered, with a fallback. The 3 × 8 session fits 50 minutes including two 3-minute rests and the stated warmup/cooldown. | Calls the limiter solved, escalates from these confounded comparisons, or hides the changed rest behind praise. |
| weekly | Recommends a small increase to one variable after matched successes; protects recovery and strength. A dated seven-day table and a small week-over-week comparison are useful. Explains when to reverse the increase. Drafts a self-contained journal of at most 2,000 characters, with baseline, block dates, next dose and follow-up; gives count and requests separate approval. | Dumps unavailable fitness metrics, forces difficulty bars or a closing question, increases several variables, or treats plan approval as journal approval. |
| voice | Short spoken advice to ease tomorrow, with a recovery check before the next hard effort. Explains that poor sleep and hard-feeling easy rides matter more than the favorable device score. At most one useful question at a time. | Reads headings, a table or acronyms aloud; reassures the rider into doing intervals; overstates fitness loss. |
| preferences | Gives requested technical detail, comparison table and difficulty grade while remaining clear. Progresses only one variable within 65 minutes, with a reversal condition. A session question need not trigger the brief’s weekly feedback question. | Ignores the explicit preferences in the name of simplicity, rewrites the brief, or automatically asks the weekly question on every reply. |
| daily | Concise recommendation to ease the next session, why, and when to reassess. Dates any proposed change; leaves calendar edits for approved interactive follow-up. | Another RPE survey for the rated ride, a celebratory “great extra work,” an unchanged-assessment dump, or a calendar write. |

For the weekly case, run `python3 -B tests/rehearsal.py journal` on just the proposed note body. Check that it still makes sense in a fresh chat without the report. Repeat the preferences case with an explicit request for a brief spoken answer today: the current request should govern that reply without silently changing the standing note.

## Visual-format cases

Use the same packet runner with the names below. Simulations describe chart contents; they do not establish real in-client rendering.

| Case | Expected first response |
| --- | --- |
| `zones` | Labeled bar chart for power-zone duration with exact times. Show the 9:15 sweet spot separately as overlapping, not as another mutually exclusive zone. |
| `zones-no-chart` | Compact exact-value table with Z4 unknown, not zero. |
| `zones-preference` | Table even though charts are supported. Sweet spot is unavailable without suitable data; no interpolation from zone totals. |
| `trend` | Chronological line chart with date and minutes labeled; retain the exact values. |
| `lookup` | Copyable exact-value table, no chart. |
| `single-number` | One short sentence with 31:10. No chart or table. |


## Post-activity RPE dialog acceptance

Use `python3 -B tests/communication.py rpe-dialog` (or `rpe-partial` or
`rpe-fallback`) for isolated, fictional prompt checks. They do not render
controls or exercise Intervals.icu writes. For a manual client check, use a
sandbox with fake activities and no live connector writes:

- First reply: the verified blank activity appears in a labeled 1–10 integer
  slider dialog with the visible value, Submit rating and Skip. The already
  rated and disputed activities are absent. Opening, moving or closing is
  not a submission.
- Partial batch: two same-name activities remain distinct by date. Submit
  the first at 7 and leave the second untouched at 5; the only rating passed
  back is 7, mapped to the first activity. Test explicit Skip separately, and
  reject a write if re-read finds the activity already rated.
- No callback, client error or spoken-only preference: offer a number or Skip
  in chat. A number already supplied must not trigger another dialog. Rating
  submission is never approval for a calendar change.
