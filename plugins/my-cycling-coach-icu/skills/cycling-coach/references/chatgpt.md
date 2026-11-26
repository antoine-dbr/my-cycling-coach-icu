# ChatGPT adapter (v1)

ChatGPT is the v1 target; actual surface and scheduled access require live validation. Installing a skill does not authorize the official Intervals connector or prove a task can access it.

## Connection

Require Intervals.icu Supporter access and a separately authorized official Intervals MCP Connector using its documented OAuth flow at `https://mcp.intervals.icu/mcp`. Reuse an existing connection. Do not ask for API keys in chat or add a replacement server.

If coaching-file tools are absent, distinguish actual assistant capabilities from server support. Refresh tools in connector settings; reconnect only when required permissions changed, retaining Library Update for coaching notes. Follow current official instructions; never disconnect/reconnect automatically. Stop dependent calls if Connect/Reconnect or approval blocks execution. Actual tool schemas and required confirmations govern coaching-file writes.

## Weekly delivery: copy/paste handoff

Proactively offer a prompt during onboarding; acceptance means generate it, not create a task. Render the bundled setup asset with title, confirmed IANA timezone, schedule and full self-contained run instructions. Default Sunday 18:00 local including DST; honor another chosen time. Ask only for missing time/timezone, not which automation tool they use. No scheduling API, task-list inspection, schedule mutation or automatic diagnostic is part of setup, even when tools are available.

Give one clearly labeled setup-request code block for an assistant capable of scheduling tasks. Explain that a separate-fields editor uses the title/schedule as configuration and only the run instructions as its recurring body. The wrapper requests task creation once; the recurring body must never create or reschedule tasks. Never output unresolved placeholders, local repository paths, credentials, medical details, raw ride histories or a stale athlete profile. The task reads current preferences and evidence from Intervals each run.

Tell the rider to check for an existing weekly coaching task and update it instead of making a duplicate, ensure the official connector is available in that tool, and use its “Run now” control after manual setup. Do not inspect or change host tasks yourself. Prompt delivery does not need a successful scheduled diagnostic, Project-upload access or prior-chat history. The run instructions can stand alone; when the installed coach skill is available they also use its current method.

A generated prompt does not install integrations, create/enable a task, or verify unattended access. If the rider reports task creation, label it user-reported. Verify scheduled reading only with actual run evidence containing current Coaching-file and activity data. Missing scheduler capabilities are limitations, not grounds to fabricate training or disguise a reminder as a digest. Profile onboarding completes whether automation is skipped, prompt-ready or awaiting testing.

Save preference, prompt-ready/created/verified state and any known task details only through normal Coaching-file preview/approval/readback. Prompt acceptance is not approval of an unseen profile replacement. Respect saved skips and existing schedules. For later time changes provide updated copyable configuration and remind the rider to change the real task; a profile edit does not reschedule it.

## Daily delivery: the same user-controlled handoff

For a daily coach conversation, use the [daily setup asset](../assets/daily-automation-setup.md) and [daily run instructions](../assets/daily-automation-prompt.md). Default to around 18:00 daily in the confirmed rider IANA timezone (flexible_schedule); use exact_schedule for a requested exact time. Honor a chosen cadence/time and DST. The rider pastes the handoff into their scheduling agent; this coach neither inspects nor mutates host tasks during setup. Include the full recurring body, with resolved title/schedule/timezone, and keep its setup wrapper outside the loop.

This is separate from the weekly digest. Preserve the weekly choice and task when offering, skipping or changing daily delivery. Track daily choice and prompt-ready/user-reported-created/verified state separately. Do not promise notifications on a specific device or unattended access without run evidence. The host controls delivery settings. The daily check-in covers activity feedback, rest-day recovery and late-ride catch-up; it is not an instant upload webhook. Scheduled output is read-only. Saving the reported 1–10 effort directly as native activity RPE is an interactive, authorized, verified connector write; chat alone is not persistent feedback for later coaching.
