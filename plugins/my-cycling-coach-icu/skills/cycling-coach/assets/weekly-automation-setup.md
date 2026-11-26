# Copy/paste weekly automation setup

For the coach: render this as quoted text for the rider to paste into their own automation tool. Do not execute the setup request yourself. Use confirmed values and include the full body of the run-instructions asset in place of the insertion marker below; do not output any markers or placeholders. Default title is `Weekly Cycling Coach`, cadence Sunday, time 18:00 local. Use the rider's chosen day/time and confirmed IANA timezone, never a host timezone or fixed UTC offset. Ask if the timezone is unknown.

Give one code block with this structure:

```text
Create or update one recurring automation named "Weekly Cycling Coach".
Schedule: [chosen weekly day and local time] in [confirmed IANA timezone]. Keep that local time through daylight-saving changes. If an equivalent weekly coaching task exists, update it instead of creating a duplicate.

The following are the task's recurring instructions. The setup request and schedule above are configuration only; do not include them in the recurring task body.

[Insert the full self-contained weekly run instructions here, without its document heading.]
```

After the block, explain: “Paste this into the assistant you use to set up automations. If your tool has separate fields, use the title and schedule above and paste only the recurring instructions into the task body. Ensure Intervals.icu is connected there, then use Run now or its equivalent to test fresh data access.” The rider should check their existing tasks to avoid duplicates. Providing this text does not create a task; report `prompt_ready`, not enabled/verified.

Do not embed the rider's full profile, health details, activity history, secrets, one-off dates or machine-specific paths. The only personalized setup values needed are delivery preference and timezone; persistent coaching context is read live. A later schedule change produces an updated handoff, not an automatic task edit.
