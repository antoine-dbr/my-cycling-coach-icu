# ChatGPT development setup

Requires Intervals.icu Supporter access, a ChatGPT surface/account that supports the required plugin and official connector, and current coaching-file tools. Installation paths and account eligibility vary; do not promise all accounts or mobile surfaces work.

## Local pilot

1. Run validation/tests/build from the README.
2. On a supported local ChatGPT desktop development client, open this repository. Its `.agents/plugins/marketplace.json` makes the development plugin discoverable. Refresh/restart the client and install/enable **My Cycling Coach ICU Development → My Cycling Coach ICU**. This cloud checkout's marketplace is not automatically the user's desktop checkout; clone/sync the dev branch locally when needed. Never copy over unrelated personal marketplace settings.
3. Separately connect the official **Intervals MCP Connector** following its [current setup guide](https://www.intervals.icu/connector/). Use OAuth and authorize required access, including Library Update for coaching notes. Reuse a working connection.
4. Verify actual `get_coaching_file` and `save_to_coaching_file` tools exist. If status reports updated tools, refresh them. If it reports new permissions, reconnect through settings and approve the new permission. Do not assume a server listing means the assistant can invoke those tools.
5. Say “Use My Cycling Coach ICU to set up my coach.” Review note changes, approve, and ask for a readback. The coach then offers the combined weekly review/week-ahead automation, explains its value, and gives you a skip option. Accept to receive a personalized copy/paste setup prompt, choose another time, or skip and use coaching on demand. Profile onboarding can complete in all paths. The coach does not call scheduling APIs or create diagnostic tasks.
6. Open a fresh chat and ask for a week proposal. Verify it retrieves the saved profile/current state, honors restrictions, and does not ask you to repeat known details.

The ZIP is a development/submission artifact. Do not assume ChatGPT web accepts arbitrary user ZIP installation. Use the installation mechanism actually offered by the account; workspace or public directory distribution has separate authorization/review requirements. The skill does not need an invented connector dependency ID to work with an existing authorized connector.

## Weekly delivery: paste into your automation tool

At the end of onboarding, accept the offer of a weekly-coaching setup prompt or ask for it later. The coach gives one copyable setup request with a title, schedule (Sunday 18:00 by default), confirmed IANA timezone, and full self-contained recurring instructions. No automation tool access is needed in the onboarding chat. The prompt reads your current Coaching file each run rather than embedding personal records.

Paste the setup request into the assistant you use to configure automations. For an editor with separate fields, use the title and schedule as configuration and paste only the recurring instructions into the task body. Do not put the task-creation wrapper into recurring instructions. Check existing tasks and update an equivalent weekly digest rather than duplicating it.

Ensure the chosen tool can access the official Intervals connector. After configuring the task, use Run now or its equivalent in that tool to check fresh Coaching-file and activity reads, correct date cutoff, and read-only output. A changed preference saved through the normal approved flow can help distinguish a fresh read from old chat context. The installed coach skill is optional for these self-contained run instructions; live Intervals data is required. This test is not a separately scheduled diagnostic and does not block receiving the prompt.

A delivered prompt means prompt-ready, not a created/enabled/verified task. A rider's report of creation is labeled user-reported until an actual run provides verification evidence. Saving this status uses normal coaching-file approval. The coach never silently creates/updates a task during setup. Missing scheduler access must not produce fabricated coaching or a reminder disguised as a digest. Skipping remains fully supported; on-demand reviews work independently.

## Daily coach check-in handoff

Ask for the daily check-in setup prompt, independently of the weekly digest. Default delivery is around 18:00 daily in the confirmed rider timezone; the rider can choose another time or skip. Paste its full setup request into the scheduling agent. Use flexible_schedule for the approximate default, or exact_schedule for a requested exact time. Keep the setup wrapper outside the recurring body, and update an equivalent daily task instead of duplicating it. Preserve the weekly digest.

The check-in reviews each distinct activity, requests native RPE 1–10, and asks about recovery. It covers rest days and yesterday's unrated catch-up; it cannot guarantee immediate feedback or arbitrarily late uploads. Reply using the activity labels. Hard efforts (RPE 5–10), unexpected difficulty and incomplete sessions require targeted follow-up before deciding the next workout. Save the reported number directly as native activity RPE; feel remains separate. Provide the full ten-point coaching guide when the rider asks how to grade. Only responses saved and verified on the corresponding Intervals activities become persistent evidence for later coaching. Scheduled runs remain read-only; replies and any calendar changes use the interactive write flow. A plain chat reply is not an automatic survey submission.

Use Run now after user-controlled setup to check real data access, current local dates/cutoff and feedback mapping. Test notification delivery in the chosen host separately. No task is created by handing over the prompt, installing or building the skill.

## Pilot checklist

- Record ChatGPT surface, account eligibility, plugin version and runtime fingerprint.
- Verify Supporter gating, revoked access, and missing-tool behavior.
- Verify approved profile/state persistence across fresh chats.
- Complete onboarding with the weekly offer, then test prompt generation, custom time, missing timezone, skip and absent automation tools. Inspect that the prompt has full instructions and resolved schedule values, without personal history or local paths. No path should call scheduling APIs or create a diagnostic; prompt-ready must not mean task-created.
- Exercise one calendar change and one memory update with exact preview and readback.
- Verify unresolved illness survives event expiry and restart.
- Manually configure the task and check live data, actual cutoff, DST recurrence and delayed execution behavior. The recurring body must not create or modify automations.
- Verify mobile reads and approved writes separately before advertising mobile support.

Use synthetic records for behavioral evals; use a consenting pilot account only for necessary live writes. No such writes are executed by repository scripts.

Sources checked 2026-11-25: [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins), [submission](https://developers.openai.com/plugins/deploy/submission), [Intervals coaching notes](https://www.intervals.icu/connector/coaching-rules/).
