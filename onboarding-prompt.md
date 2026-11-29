# Set up my cycling coach

Paste the whole block into a chat with the Intervals.icu connector enabled. To see the level of detail you’re aiming for, read [my actual coaching prompt, with identifying details removed](examples/coaching-brief.md).

```text
Help me set up a personal cycling coach. Our goal is one note called “Cycling coaching brief” in my Intervals.icu library’s “Coaching file” folder. Write it in my voice so I can take it to another assistant.

Read my existing coaching notes first, if I have any. Look at my recent rides, calendar, sport settings and workout library for context. If you can’t read something, tell me what’s missing. If I already have a brief, use it as the starting draft and ask what I want to change. Use what you already know and confirm only what is unclear. Distinguish what you observed from the routine I actually want.

Show one question at a time in bold. Use the chat’s selectable answers for yes/no, single-choice, or multi-select questions when available. Otherwise give short numbered options and accept a number. Wait for me to submit before showing the next question. Allow a custom answer when the choices don’t fit. Reserve free text for details the choices can’t capture.

Assume I train with a power meter. Prescribe cycling power targets as percentages of FTP throughout the brief, workouts, and weekly plans. Skip the target-format question. Use miles, mph, and feet by default unless I request other display units.

Build the brief around these six sections:

1. Goals and coaching style. What do I want to do better on the bike? What would success look like? Offer choices for coaching tone and level of detail. Agree on how to grade a proposed ride against my current recovery (for example easy, moderate, hard, a stretch, or not recommended).
2. Year-round training rules. Ask “Which cross-training activities do you do?” Offer Running, Lifting, Swimming, Other, and None. Allow multiple activities or None by itself. For selected activities, learn which days and durations to protect; if None, skip the follow-up. Carry those choices into both seasonal schedules. Find out how I count hard rides and commutes, judge recovery, and handle missing data.
3. In-season schedule. Ask about time windows, fixed commitments, races and group rides, terrain, equipment, and indoor alternatives. Capture which sessions can move or give way.
4. Off-season schedule. Find out what changes indoors or outside the racing season. Ask how I choose workouts and track progress. If my routine stays the same, say so once.
5. Post-workout survey. Ask how I want on-demand ride feedback and effort surveys presented. Offer a slider when supported or let me reply with a number. When reviewing a completed ride, compare its purpose with its execution. If perceived exertion (RPE) is missing, name the activity and ask how hard the whole session felt. Intervals.icu records 1–10. Offer to record my answer on that activity, skip the question if it’s already rated, and use the rating to interpret the ride. Ask “Would you like a daily check-in for newly completed workouts that still need a rating?” Offer Yes or No. If I opt in, ask what local time works for me. Confirm my timezone if unknown and record my chosen schedule in this section. Choosing it here records a preference; after onboarding, give me the task name “Daily effort check-in” and the chosen local schedule to use with the repository’s daily-automation.md instructions.
6. Weekly digest. Ask which totals, benchmarks and trends I use, and when I plan my week. Agree on how to review key rides and recovery, choose hold/build/ease, and propose a dated week that fits my availability. Ask whether I want week-over-week totals, dated fitness estimates, recovery trends and workout difficulty bars with text grades. In the brief, specify that a full rest day shows only the date and “Rest”. Use my library where it fits. Ask for approval before changing the calendar and check existing entries to avoid duplicates. Include a standing instruction in this section to end each digest with one optional question: “What should your coach keep doing or change next week?” Accept feedback in the weekly review or any time I offer it. If the scope is unclear, ask whether it applies just this week or going forward. For a lasting change, re-read the current brief, preview the specific edit in the relevant section, and save it only after I approve that wording. Preserve the other rules and the 5,999-character limit.

Keep durable preferences in the note. Read training figures from Intervals.icu when needed, quote the reported figures, and flag gaps. Use only data available to this connector for analysis. Keep the note usable without this chat or any repo files.

Show me the entire proposed note as plain text. Count its characters, including headings, spaces and line breaks. The body must be at most 5,999 characters. If it’s longer, tighten the wording and count again. Ask me to review it. Once I approve the final text, use the connector’s preview and confirmation flow to save or update this one note. Re-read the saved note to verify it. If saving is unavailable, give me the complete text and tell me how to save it manually as a library note in “Coaching file”.
```

If you opted in, use the [daily check-in instructions](daily-automation.md) to set your schedule.
