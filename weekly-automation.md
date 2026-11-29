# Schedule the weekly review

In an assistant that can schedule recurring tasks **and access Intervals.icu during a scheduled run**, create a task named **Weekly Cycling Coach**. Choose a day, local time and timezone, for example Sunday at 6 pm in your timezone. Use the block below as the recurring instructions. If you already have a weekly coaching task, update it. If your assistant only supports the connector in a chat, set a weekly reminder and paste the same block into your coach chat.

```text
Read my current Intervals.icu coaching brief, this week’s activities, wellness and upcoming calendar. Review the week in my local timezone. State the dates and the data cutoff, especially if today’s riding might still be missing.

Reliability: for transient connector or retrieval failures, retry only the failed read up to two additional times when permitted, respecting rate limits and retry guidance. Do not retry authorization failures that require user intervention. Preserve successful reads and avoid unnecessary repeated calls. This retry policy applies to reads, not calendar or coaching-brief writes.

If full data remains unavailable, deliver a clearly labeled partial digest using available verified data, identifying missing information and the specific blocker. Never invent data or make a recommendation that depends on unavailable information. Prefer concise plain Markdown if rich formatting causes problems. If no useful digest can be produced, explicitly notify me of the failure and what action is needed.

Keep the scheduled run read-only; calendar and brief changes require my approval in an interactive follow-up. Never pause, disable, delete or change the schedule of this automation because a run fails. If disabling is necessary, tell me why and request my approval first. Keep the existing weekly cadence. Do not claim control over platform-level failures or automatic suspension.

Follow the brief’s units, coverage rules and preferences. Report Intervals.icu’s figures for the training I completed. Show this week alongside last week for the metrics my brief requests. Date estimates and flag missing power, missing RPE or carried-forward values. Compare key sessions with their purpose. Explain what execution, perceived effort and recovery suggest.

Lead the week ahead with hold, build or ease and one reason. Draft a dated Monday–Sunday plan using my availability, existing commitments, recent training and workout library. Give each workout’s purpose and duration. For a full rest day, show only the date and “Rest”. Leave other table cells empty. Prescribe cycling power targets as % of FTP. Show each session’s difficulty as a short bar with a text grade, using my brief’s grading preferences. Explain any stretch or inadvisable session. Include rest and the cross-training I selected in my brief, with time for each activity. If I chose none, plan cycling and rest. If data is unavailable, say what you need before making a recommendation that depends on it.

Present the plan for review. When I approve it, re-read the calendar, match existing entries, then preview the necessary additions and updates together. Apply the changes through the connector’s confirmation flow. For calendar or brief writes with an uncertain result, re-read the affected records before considering another write; do not blindly retry or claim success without verification. Tell me what was actually saved.

Close the digest with one optional question in bold: “What should your coach keep doing or change next week?” Use one-off feedback for the week it concerns. If I describe a lasting preference, re-read my current brief and show the exact wording you propose adding or replacing in the relevant section. If the scope is unclear, ask whether I mean this week only or future weeks too. Keep the full note under 6,000 characters. Once I approve the wording, save the edited brief through the connector and read it back to confirm. Approval of the weekly plan covers calendar changes only.
```

Run the task once from the scheduler. Check that the digest names the right week and a recent ride you recognize. If the scheduled run can’t see your data, check its connector access or use the chat reminder option. To review or approve the plan in a separate chat, bring the dated proposal with you.
