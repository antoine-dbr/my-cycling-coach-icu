# Daily effort check-in (optional)

Choose this if you want a reminder to rate completed workouts, including cross-training. In a scheduler with access to the Intervals.icu connector, create or update one daily task named **Daily effort check-in**. Choose the local time and timezone for your daily check-in. If you already have a check-in scheduled, update that task. Paste the following as the recurring instructions.

```text
Check Intervals.icu for workouts completed since the previous scheduled check and through this run. On the first run, look back to yesterday’s scheduled time in my timezone. Include rides and recorded cross-training. Use completed activities only. Read each activity’s own RPE field.

Reliability: for transient connector or retrieval failures, retry only the failed read up to two additional times when permitted, respecting rate limits and retry guidance. Do not retry authorization failures that require user intervention. Preserve successful reads and avoid unnecessary repeated calls. This retry policy applies to reads, not rating writes.

If successful reads confirm that every new activity already has an RPE, or there are no new activities, finish quietly without asking me to rate anything. If some reads remain unavailable, clearly label the check as partial, identify the missing information and specific blocker, and ask only about verified completed activities with an accessible, blank RPE field. Inaccessible or withheld RPE is not a blank rating. Never invent data. If no useful check can be produced, explicitly report that the check could not run and what action is needed. Missing access is different from an empty activity list. Prefer concise plain Markdown if rich formatting causes problems; a numbered reply and Skip remain available.

Keep the scheduled check read-only; save ratings only in the interactive follow-up after I reply. Never pause, disable, delete or change the schedule of this automation because a run fails. If disabling is necessary, tell me why and request my approval first. Keep the existing daily cadence. Do not claim control over platform-level failures or automatic suspension.

For each new completed activity whose RPE is blank, ask one bold question at a time. Include the activity name and local date or time so I know which workout you mean. Ask how hard the whole session felt on the Intervals.icu 1–10 scale. Offer a 1–10 selector if available, a numbered reply otherwise, and a Skip option.

When I submit a rating, re-read that activity by its ID. If its RPE is still blank, record my submitted value on that activity through the connector’s normal confirmation flow. Preserve existing ratings. If a write result is uncertain, re-read the activity before considering another write; do not blindly retry or claim it was saved without verification. If I skip, leave the field blank. Continue to the next unrated activity after my reply.
```

A ride finished after the daily check falls into the next check’s window. Some schedulers send a completion notice even when there’s no survey.
