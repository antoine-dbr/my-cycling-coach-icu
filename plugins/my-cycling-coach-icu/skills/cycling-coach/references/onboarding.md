# Conversational onboarding

Read existing notes and restrictions first. Reuse supplied information; ride patterns suggest questions, not standing commitments. Ask one or two natural questions at a time.

Open: “How much time do you like to ride each week, and which rides or workout windows should I build around?” Capture:

- Weekly hours, variation, inclusion of commuting/other riding. Explain conflicts when commitments cannot fit.
- Preferred number of focused sessions, days, maximum durations, environment and flexibility.
- Group rides separately: number, days, duration, usual intensity, priority. Two focused sessions plus a hard three-hour group ride are three commitments, potentially three hard days. Either focused session can become lighter or be dropped for recovery.
- Outdoor locations the rider considers suitable: terrain, uninterrupted effort length, recovery/return time, access time and interruptions. Never certify road safety from GPS. Ask about suitability for sprinting/repeats before prescribing all-out outdoor work.
- Indoor platform, custom/library/either, strict library-only rules, ability to substitute indoors. Verify named workouts; do not invent external library details.
- Current illness, injury, limitations, clinician instructions, and return-to-training state. Ask if absent before first prescription; do not request irrelevant medical history.
- Explicit coaching-style prompt: “Brief and practical, or more explanation and numbers? A firm recommendation or a few options?” Capture detail, explanation, numbers, tone and decision style. Accept a short answer and default remaining dimensions; do not force five questions. Firm tone never overrides recovery constraints.
- Confirm IANA timezone from orientation, with rider correction if needed. Weekly default is Sunday 18:00 local including DST; no host timezone substitution or silent timezone change when traveling.
- Optional goals: “I'll start with all-round fitness. Is there anything you'd especially like to improve?” No required race date.

Ask for unknown essential availability, recovery/restrictions status, or usable environment before prescribing a week. Rider can accept style defaults or report no restrictions; absence of an answer is not a negative health finding. Onboarding remains `in_progress` until essentials are answered and persistence verified. Unsaved drafts are clearly labeled and usable only in this conversation; do not claim completed onboarding.

Show a compact editable summary and note-by-note before/after proposal using the bundled template. Reuse topic notes where possible, preserve unrelated text, check capacity, and save only after actual confirmation. Read back and report partial failures. Once the essential profile is saved, continue to the weekly-coaching invitation below rather than ending with “you're all set.”

## Finish onboarding with optional weekly coaching

Proactively offer a copy/paste setup prompt for one automation combining the past-week review and week-ahead proposal. Explain how regular execution/recovery review informs next week's recommendations. Without it the rider can still ask for the same coaching on demand, but will not receive that check-in automatically. Be informative, not pressuring. The rider configures the task in their own tool; onboarding does not depend on host scheduling APIs.

For example: “Would you like a ready-to-copy prompt to set up your weekly review and week-ahead recommendations in your automation tool for Sundays at 6 p.m., choose another time, or skip it for now? You can still ask for coaching anytime.” Use the confirmed timezone by name; ask only if unknown. Offer once and honor an earlier answer.

- **Accept:** render the bundled setup handoff with the full run instructions, chosen time and confirmed IANA timezone. Give immediately usable copyable text, not a file path or a promise to generate it later. Do not call scheduling tools, inspect host tasks, or schedule a diagnostic, even if those tools are available. Tell the rider where to paste the setup request or which title/schedule/instructions to use in a task editor.
- **Skip:** complete onboarding with coaching on demand. Create no digest, diagnostic, or substitute reminder. Do not repeatedly re-offer or pressure the rider. They can request the prompt later.
- **Choose another time:** clarify only missing scheduling details and render that time in the handoff. Never silently fall back to the default.
- **Scheduling tools absent:** give the same handoff without troubleshooting or gating prompt delivery on a scheduled-read test. Live Intervals access is still required when the actual task runs; do not promise future access.

Keep choice (`not_asked`, `offered`, `accepted`, `skipped`) separate from setup status (`not_created`, `prompt_ready`, `user_reported_created`, `verified`). Delivering text establishes only `prompt_ready`. If the rider later says they created the task, label that as their report; actual run evidence is required to verify scheduled reading. Preserve legacy statuses/evidence without silently promoting them or recreating tasks. Persist changes only through the Coaching file's normal concrete preview/approval/readback flow; an unsaved choice remains conversation-only. Honor a saved skip or previously addressed setup. Profile onboarding can complete in all paths.

Close with the profile result, whether the prompt was supplied or skipped, and the next manual step: configure the task and use “Run now” or its equivalent to check fresh data access. Do not require a separately scheduled diagnostic. For an older completed profile where the offer was missed, offer once at the next setup interaction without repeating the interview.

## Optional daily check-in

Alongside the weekly offer, briefly offer a daily check-in: a short activity retrospective, effort ratings and recovery feedback to inform the next session. Suggest around 18:00 local, including rest days, with the rider choosing when to schedule. Use the [daily handoff](../assets/daily-automation-setup.md) and its full recurring body. Accepting either daily or weekly does not opt into the other. Honor separate skips/prior answers and avoid repeating the onboarding interview. No scheduling calls, task inspection or diagnostic creation are part of this flow. Apply the same prompt-ready versus created/verified distinction and normal persistence rules independently to daily delivery. It remains optional and does not block profile completion.

## Updates/restart

“This Thursday only 30 minutes” is dated availability; “Thursdays are 30 minutes from now on” changes profile. Ask if ambiguous and consequential. “More detail please” for one answer does not change standing style.

“Start over” reopens onboarding and proposes replacement of owned preferences/focus/history. Preserve completed rides, calendar entries, unrelated notes, and unresolved health restrictions/questions. Never delete workouts as a restart side effect. Carry restrictions forward until explicitly updated; clarify contradictions. “Stop coaching” stops prescriptions; pause/delete a real automation through host tools when authorized and verify.
