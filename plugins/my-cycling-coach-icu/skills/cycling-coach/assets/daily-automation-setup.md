# Copy/paste daily coach check-in setup

For the coach: render this handoff for the rider to paste into their scheduling agent. Do not execute it, inspect tasks or create a diagnostic. Default title: `Daily Coach Check-in`. Suggest daily around 18:00 in the confirmed rider IANA timezone, including DST; honor the rider's chosen time. Ask only for an unknown timezone or consequential ambiguity. A preference already supplied is sufficient; do not request it again. The rider controls whether and when to schedule.

Render one code block below with all markers replaced and the complete [daily run instructions](daily-automation-prompt.md), without the document heading. Do not send unresolved placeholders, a file path or a promise to supply the instructions later.

```text
Create or update one recurring automation named "Daily Coach Check-in".
Schedule: daily around [chosen local time] in [confirmed IANA timezone], preserving local time through daylight-saving changes.
Timing mode: flexible_schedule for an approximate time; use exact_schedule if I requested an exact time.
Schedule rule: RRULE:FREQ=DAILY;BYHOUR=[chosen hour];BYMINUTE=[chosen minute];BYSECOND=0
Check for an equivalent daily coach check-in and update it rather than creating a duplicate. Keep my separate weekly review unchanged.

The setup request and schedule are configuration only. Use only the following recurring instructions as the task body:

[Insert the full self-contained daily run instructions here.]
```

Resolve the timing-mode sentence to one chosen mode; do not leave alternatives in the rendered configuration. Render the actual matching RRULE and, if the destination requires VEVENT, wrap it in BEGIN:VEVENT / END:VEVENT with the confirmed timezone in its configuration. Do not supply a stale start date. For an exact time remove “around.” Default around 18:00 uses flexible_schedule; daily is the recurrence, not a promise of instant post-upload delivery.

After the block, explain where to paste it. In a separate-fields editor, title/schedule are configuration and only the recurring instructions belong in the prompt. Ensure the official Intervals connector is available there; use Run now to verify fresh reads. Delivery and notifications depend on that host's settings. A reply is an interactive follow-up, not an automatic background survey write.

Report only `prompt_ready`. A user-reported creation and verified run are separate states. Do not embed athlete history, health details, credentials or machine-specific paths. Later schedule changes produce another handoff, not a host task edit. Track daily and weekly preferences/status separately and save them only through the normal Coaching-file approval flow.
