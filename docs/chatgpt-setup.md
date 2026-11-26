# ChatGPT development setup

Requires Intervals.icu Supporter access, a ChatGPT surface/account that supports the required plugin and official connector, and current coaching-file tools. Installation paths and account eligibility vary; do not promise all accounts or mobile surfaces work.

## Local pilot

1. Run validation/tests/build from the README.
2. On a supported local ChatGPT desktop development client, open this repository. Its `.agents/plugins/marketplace.json` makes the development plugin discoverable. Refresh/restart the client and install/enable **My Cycling Coach ICU Development → My Cycling Coach ICU**. This cloud checkout's marketplace is not automatically the user's desktop checkout; clone/sync the dev branch locally when needed. Never copy over unrelated personal marketplace settings.
3. Separately connect the official **Intervals MCP Connector** following its [current setup guide](https://www.intervals.icu/connector/). Use OAuth and authorize required access, including Library Update for coaching notes. Reuse a working connection.
4. Verify actual `get_coaching_file` and `save_to_coaching_file` tools exist. If status reports updated tools, refresh them. If it reports new permissions, reconnect through settings and approve the new permission. Do not assume a server listing means the assistant can invoke those tools.
5. Say “Use My Cycling Coach ICU to set up my coach.” Review note changes, approve, and ask for a readback. The coach then offers the combined weekly review/week-ahead automation, explains its value, and gives you a skip option. Accept to start setup, choose another time, or skip and use coaching on demand. Profile onboarding can complete in all three paths; only acceptance authorizes scheduling.
6. Open a fresh chat and ask for a week proposal. Verify it retrieves the saved profile/current state, honors restrictions, and does not ask you to repeat known details.

The ZIP is a development/submission artifact. Do not assume ChatGPT web accepts arbitrary user ZIP installation. Use the installation mechanism actually offered by the account; workspace or public directory distribution has separate authorization/review requirements. The skill does not need an invented connector dependency ID to work with an existing authorized connector.

## Weekly delivery

Accept the onboarding invitation for one combined weekly review and week-ahead task, defaulting to Sundays at 18:00, or ask for it later. Confirm the IANA timezone and validate a one-time scheduled read of installed instructions, current coaching notes and recent activities before treating unattended operation as supported. The saved profile records choice and actual setup status separately from the delivery preference. A skipped or pending automation does not block completed profile onboarding. Missing tools or pending validation must be explained rather than reported as a successful setup.

Use the bundled automation prompt and actual host scheduling tool. Read the returned task ID, exact recurrence and timezone before reporting success. Inspect existing tasks to prevent duplicates. Change a harmless saved preference through approved writes before the scheduled diagnostic so a fresh read can be distinguished from stale chat context. Verify the result contains that new preference and a current activity ID/date. Do not use project-upload access as an assumption.

The recurring task is read-only: recommendations and proposed memory changes. In follow-up, the coach re-reads, reconciles new data, and applies approved changes through connector confirmations. If scheduled tool/resource access fails, label that capability unavailable and use on-demand coaching; offer a reminder only with the rider's choice.

## Pilot checklist

- Record ChatGPT surface, account eligibility, plugin version and runtime fingerprint.
- Verify Supporter gating, revoked access, and missing-tool behavior.
- Verify approved profile/state persistence across fresh chats.
- Complete onboarding with the weekly offer, then test accept, custom time, skip, and unavailable/pending setup. A skipped offer must not create a reminder or recur in every chat; existing verified tasks must not duplicate.
- Exercise one calendar change and one memory update with exact preview and readback.
- Verify unresolved illness survives event expiry and restart.
- Check weekly task at the real cutoff, DST recurrence, and delayed execution behavior.
- Verify mobile reads and approved writes separately before advertising mobile support.

Use synthetic records for behavioral evals; use a consenting pilot account only for necessary live writes. No such writes are executed by repository scripts.

Sources checked 2026-11-25: [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins), [submission](https://developers.openai.com/plugins/deploy/submission), [Intervals coaching notes](https://www.intervals.icu/connector/coaching-rules/).
