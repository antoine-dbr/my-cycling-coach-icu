# ChatGPT adapter (v1)

This file contains host behavior; coaching references and memory formats are portable. ChatGPT is the only validated target intended for v1, but live validation is required before claiming any surface works. Installing a skill does not authorize the official Intervals connector or prove scheduled access.

## Connection

Require an Intervals.icu Supporter account and separately connect the official Intervals MCP Connector using its documented OAuth flow at `https://mcp.intervals.icu/mcp`. Use existing authorized connection when present; do not ask for API keys in chat. No Flex-owned server, mirrored athlete store, or bundled replacement connector is needed.

If coaching-file tools are absent, compare actual assistant capabilities with connector status. Refresh tools in ChatGPT's connector settings; reconnect when new Library permissions are needed and retain Library Update. Follow current official instructions; do not disconnect/reconnect automatically. If Connect/Reconnect or approval UI blocks execution, stop dependent calls and wait. Do not claim data access from server tool listings alone.

Tool namespace prefixes are discovered, never hardcoded into coaching logic. The live `save_to_coaching_file` schema defines preview, token and approval requirements. Host tools for automation similarly vary; use actual schemas and verify results.

## Weekly setup

During onboarding, proactively invite the rider to enable the combined weekly review/week-ahead task, explain its regular coaching value, and offer a clear skip option. Accepting that offer is a scheduling request. Only set up a schedule after the rider accepts or independently requests it; skipping must not create a task or reminder or prevent completed profile onboarding. Reuse an existing coach automation when present rather than creating duplicates. Confirm the rider's IANA timezone from their settings/current statement; never use the execution machine timezone. Default delivery: Sunday 18:00, exact schedule, DST-aware; honor a different rider-selected cadence/time. An illustrative default recurrence is:

```text
BEGIN:VEVENT
DTSTART;TZID=<CONFIRMED_IANA_TIMEZONE>:<NEXT_LOCAL_SUNDAY_YYYYMMDD>T180000
RRULE:FREQ=WEEKLY;BYDAY=SU;BYHOUR=18;BYMINUTE=0;BYSECOND=0
END:VEVENT
```

Resolve the next future Sunday at 18:00 from current local time, never save placeholders. If the host accepts a separate timezone field, pass the confirmed IANA zone there using the supported schedule syntax. A traveling rider must explicitly choose a new standing delivery timezone if they want it changed.

Before claiming weekly coaching works, demonstrate a real scheduled read can load this skill and read the current Coaching file and recent activities without human tool selection. A successful interactive call, task creation or server status is insufficient. A one-time diagnostic run requires the rider's requested setup authorization and supported host tooling. Do not create a recurring full digest while access is known to fail. If no scheduled read is possible, explain that weekly delivery is unverified and offer a clearly labeled reminder or on-demand review, not a fake digest.

Use the bundled weekly prompt as the automation instruction; scheduling details go in the schedule, not stale dates in the prompt. Make it explicit that the run must load the installed skill and its references. Project uploads and chat history are not guaranteed available to scheduled runs. If skill resources cannot load, stop and report setup failure. Do not embed a stale athlete profile as a substitute.

Task creation is separate from saving the profile's preferred delivery time or accepted/skipped choice. Verify created/updated schedule, timezone and task ID, then report them; distinguish a created task from verified scheduled execution. If tools or scheduled-read validation are unavailable/pending, explain the concrete next step and actual state without blocking profile completion. Stop/pause via real host tools on rider request. No task is created just by installing the plugin or saving a preference. Do not keep re-offering after a saved skip, or create a second task for an existing verified setup.
