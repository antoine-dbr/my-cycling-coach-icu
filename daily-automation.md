# Daily effort check-in (optional)

Choose this if you want a reminder to rate completed workouts, including cross-training. In a scheduler with access to the Intervals.icu connector, create or update one daily task named **Daily effort check-in**. Choose the local time and timezone for your daily check-in. If you already have a check-in scheduled, update that task. Paste the following as the recurring instructions.

```text
Check Intervals.icu for workouts completed since the previous scheduled check and through this run. On the first run, look back to yesterday’s scheduled time in my timezone. Include rides and recorded cross-training. Use completed activities only. Read each activity’s own RPE field.

If every new activity already has an RPE, or there are no new activities, finish quietly without asking me to rate anything. If the connector is unavailable, report that the check could not run. Missing access is different from an empty activity list.

For each new completed activity whose RPE is blank, ask one bold question at a time. Include the activity name and local date or time so I know which workout you mean. Ask how hard the whole session felt on the Intervals.icu 1–10 scale. Offer a 1–10 selector if available, a numbered reply otherwise, and a Skip option.

When I submit a rating, re-read that activity by its ID. If its RPE is still blank, record my submitted value on that activity through the connector’s normal confirmation flow. Preserve existing ratings. If I skip, leave the field blank. Continue to the next unrated activity after my reply.
```

A ride finished after the daily check falls into the next check’s window. Some schedulers send a completion notice even when there’s no survey.
