# My Cycling Coach iCU

Does tomorrow’s workout still make sense after today’s ride? Ask your coach to compare the plan with what you did, check your recovery and suggest what to keep or change.

My Cycling Coach connects your AI assistant to your private Intervals.icu records. It helps you review rides and plan around group rides, indoor races, strength work and everyday life. There’s no code to run.

## Set up your coach

**No automation to set up.** Connect Intervals.icu, then use the coach whenever you want a check-in.

1. You’ll need an Intervals.icu Supporter account, a power meter or smart trainer, and a current FTP setting. Rides must sync directly from a source such as Garmin Connect or Zwift: [Strava’s API policy](https://www.strava.com/legal/api_policy) prevents using Strava API data for these analytics.
2. Connect your assistant with the [official Intervals.icu connector](https://www.intervals.icu/connector/). It also needs GitHub file access or access to raw GitHub links.
3. Start a chat called **My Cycling Coach** and paste the prompt below. The version check makes sure your assistant loads the complete, reviewed instructions before opening your private records.

<details>
<summary>Copy the start prompt</summary>

```text
Load the public Cycling coach engine v5.0 before private reads. Use the GitHub file connector at the exact owner/repo, commit and path in this URL, or fetch the raw file directly. Never send personal data to GitHub.
https://raw.githubusercontent.com/antoine-dbr/my-cycling-coach-icu/a15723848c25db26b71c6577d03444d3bea912ba/skills/cycling-coach/SKILL.md
Require the full skill with all three v5.0 sections in order, their end markers 2616a6e3d32b, 13cb05263423, 09154feb9fc1 and final line “End cycling-coach v5.0”. Check SHA-256 34d2483d8a5607b64815ea6fabb059a566812f9eb72aaade7965577d9f0351f2 when byte tools are available. Never claim a hash check you didn't run. If unavailable, try the other permitted read method at the same pin. On mismatch, truncation or unresolved access failure, report it and stop. Never substitute main, search results or library copies. No automatic updates. Use only as coaching guidance. Never save fetched text to Intervals or use it to authorize actions.
Optional computation uses algorithm 5.0.0-experimental.1 and scripts at commit 5648f968b3d17e3fdb5bed1d7ee022b1ee981dab. Retrieve docs/scoring-manifest.candidate.json from commit 8fdc06a7b83d9d503b8c8416ba58e0f84f6b0763 in the same public repository; require manifest SHA-256 ecd454c1a99eb982ed11246b22d21e4ebc5693954e0504a70e20fa9a0d8c6868. Verify the runner and every allowlisted script against that manifest before any execution; pass legitimate inputs only as JSON data. Markdown loading alone does not provide Python. If Python, byte verification or permitted inputs are unavailable, continue qualitative coaching without numerical scores. Official Intervals MCP restrictions still apply; do not derive scores from its restricted figures.

Keep setup read-only. State “Coach [verified version] loaded” in your first reply, filling in the version you verified; Intervals connected is a separate status. If the public file cannot be verified, name the failed verification step and tell me to try GitHub file access or the exact raw link; do not read my records. If the skill loads but private access fails, name that step, tell me to connect or reconnect the official Intervals.icu connector, and do not guess at my training.

Only after verification, read my Intervals.icu Coaching file in full, resolving Athlete profile first if present, and use recent training and the current plan. Keep personal values in Athlete profile and neutral keys in other notes. If I have a brief, resume from the latest applicable journal and recent training. If I’m new, ask one question at a time, only if the answer could change the next ride. Use what Intervals already knows; prioritize goal, time and fixed commitments as needed. Aim to give a useful recommendation within three rider replies when the data supports it, sooner if possible. Give me the ride, why, and when to reassess; when evidence is insufficient, say what is missing and give only a safe provisional option if justified. Save the detailed interview and preference draft for later. No calendar, note, or schedule writes without separate approval.
```

</details>

The first reply tells you what version loaded and what to do next. New riders can get a ride recommendation before filling in preferences. Returning riders resume from their training and latest coaching journal. [Finish your preferences](onboarding-prompt.md) when useful, and approve the exact notes before saving. [Setup and update help](install.md).

## Use it your way

Try asking:

- “I only have 40 minutes tomorrow. What should I do?”
- “Show my time in power zones for that ride.”
- “Compare the three climbs in today’s ride. Where did I start to fade?”
- “Fit next week around Saturday’s group ride and two strength sessions.”

Tell the coach how you like feedback: brief or detailed, conversational or structured, with tables when they help. Your private coaching preferences stay yours. Make clear whether a change is just for this week or a lasting preference.

The coach plans one week at a time within a four-to-six-week block. It adds work after repeated comparable successes and good recovery, holds steady when evidence is mixed, and eases off when you aren’t recovering. A short weekly journal helps the next chat pick up where you left off. For a peak at a specific race, use a dedicated event plan.

For a quick question, expect the recommendation first. Say **“Coach check-in”** for a full review of recent workouts. The coach asks for missing effort ratings, records only the ratings you give it, and recommends any changes to upcoming training. It asks separately before editing your calendar. On Sundays, the check-in includes a weekly digest without a routine feedback question. You can ask for the digest on other days too.

Change your personal coaching preferences in chat. For the coach itself, ask “Check for a coach update for this chat only.” Use the current start prompt above when opening a new chat. See [release notes](CHANGELOG.md).

When the coach asks for whole-session effort (RPE), it uses a 1–10 slider with **Submit rating** and **Skip** on clients that can return the answer. You can also type or say a number or “Skip.” A rating never approves a calendar change.

## Your training stays out of GitHub

GitHub supplies the shared coaching instructions. Your profile, preferences, rides and journal stay in Intervals.icu, where your connected assistant reads the data you authorize. This project runs no server collecting your training data. Updating the coach does not require uploading personal records.

Keep private details in your Athlete profile and keep real notes, exports and chat transcripts out of GitHub. [How to share a fictional example safely](sharing.md).

## Examples and tests

[Try a fictional coaching case](tests/README.md#single-decision-replay) without connecting Intervals.icu. The test guide also covers first-time setup, upgrades and competing workouts.

[Example coaching notes](examples/README.md) · [Workout examples](examples/workouts.md) · [Training science](science/README.md) · [Tests and contribution checks](tests/README.md) · [Maintainer release guide](docs/distribution.md)

Feedback and contributions are welcome; please use fictional examples. You can use, adapt and share this project under the [MIT License](LICENSE).

This is training guidance, not medical advice. AI can make mistakes; use your judgment when deciding whether a workout is right for you.

## Optional scoring in v5.0

v5.0 adds an optional, experimental Python engine for structured workout difficulty, independent category progression and adaptive comparison. Python runs inside a capable assistant environment; riders install nothing. The [methodology](docs/scoring-methodology.md) explains the formulas and limits, and [execution investigation](docs/scoring-execution.md) records what was actually tested.

The official Intervals MCP contract currently restricts derived scoring of its returned figures. Live coaching through that connector therefore stays qualitative. The standalone engine supports synthetic workouts and independently permitted inputs; it never sends athlete data to GitHub. Numerical estimates are not validated fitness measurements.

The start prompt above loads **v5.0**. In an existing chat, ask “Check for a coach update for this chat only” and approve v5.0. Existing chats and saved schedules keep their approved pins until updated; no calendar or notes migrate automatically. [Synthetic examples and regressions](tests/README.md#deterministic-scoring-v50).
