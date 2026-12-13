# My Cycling Coach iCU

Turn your Intervals.icu training log into a cycling coach you can talk to. Your assistant reads your rides and coaching notes to review a race, plan a training week or decide when to ease off. No installation required.

## Try the coach in three minutes

[Download the offline demo](demo.html) using **Download raw file**, then open it in a browser. Change the rests between climbs and watch the decision change. The nine fictional cases include scripted answers and a copy button to try each ride with your own assistant. No Intervals.icu account is needed for the demo.

[Presenter guide](demo/README.md) · [Working athlete assessment](methodology/assessment.md) · [Training science and its limits](science/README.md)

## Your training stays out of GitHub

**You can use and update the coach without uploading any personal data to GitHub.** GitHub supplies the shared coaching instructions. Your rides, coaching notes and calendar live in Intervals.icu. The AI assistant you connect reads the data you authorize through the official connector. This project runs no server that collects your training data.

Keep personal details in an **Athlete profile** note in Intervals.icu. For example, a rule can say “Protect the `{{club}}` group ride.” Your coach looks up the club name in your profile. If you change clubs, only the profile needs to change.

**Sharing is optional.** Keep your real profile, ride exports, journal and chat transcripts out of commits and GitHub issues. If you want to share your rules, [make a copy with a fictional profile](sharing.md) and check it for identifying details such as routes and schedules. [See a worked example](examples/shareable/README.md).

## Requirements

- An **Intervals.icu Supporter account**.
- A **cycling power meter** (or a smart trainer that measures power) and a current cycling FTP in Intervals.icu. Cycling power targets use **% of FTP**.
- An **AI assistant that supports the official Intervals.icu MCP connector**, such as Claude, ChatGPT, or Gemini. [Connect your assistant](https://www.intervals.icu/connector/)
- **Optional:** Save a few workouts in your Intervals.icu library so the coach can prescribe them as written or adapt them to your goals and available time. [Starter workouts](examples/workouts.md)

## Who it’s for

For all-round club riders who train for year-round fitness. You know the basics of interval training and have a routine that works. You want to stay with the fast group on Saturday, climb well late in a long ride, and fit in the occasional indoor race. The coach helps you decide what to keep or change as the week unfolds.

## What it’s not

This setup doesn’t provide a fixed, event-specific training plan. If your priority is arriving at one race on a precise date in peak form, look for a plan built backward from that event, with a progression and taper to match.

## Set up your coach

**Quick start** · Connect [Intervals.icu](https://www.intervals.icu/connector/) and paste this into your assistant. If it can't open GitHub links, [copy the setup prompt directly](install.md).

```text
Help me set up My Cycling Coach from https://github.com/antoine-dbr/my-cycling-coach-icu/blob/main/install.md. Use the first setup block. Start with my existing Intervals.icu notes, ask only for missing preferences and show me what would change. Keep personal details in Athlete profile and use neutral keys in my rules. Never send my notes or training data to GitHub. Leave my calendar and schedules alone.
```

Already installed? Paste this into your connected coach.

```text
Guide me through the read-only update block in https://github.com/antoine-dbr/my-cycling-coach-icu/blob/main/install.md. Compare all three shared notes at one commit before I paste anything. Protect my personal notes, check capacity, show differences and verify everything after I reply done. Never send my data to GitHub. Leave my calendar and schedules alone. If retrieval fails ask me to paste the update block and three sources.
```

**Upgrading from v2** takes two additional note slots. [Download the offline helper](copy-engine.html) with **Download raw file** and open locally. Copy each changed plain-text note into **Library → Coaching file**. Save the engine last. [Setup, verification and rollback](install.md#update-an-installed-engine)

## What moves with you

| Where | What belongs there | When it changes |
| --- | --- | --- |
| [Cycling coach engine](engine.md) in the Coaching file | Shared method for checking data, planning a block and reviewing sessions | When you adopt a reviewed version |
| [Training science principles](methodology/training-principles.txt) and [Workout prescription methodology](methodology/workout-prescription.txt) | Working assessment, progression decisions and session design | Together with the matching engine |
| Athlete profile in Intervals.icu | Private values such as club name, schedule and route limits | When your circumstances change |
| Personal brief and optional companion notes | Goals, coaching rules, preferred feedback and references to profile keys | When you approve a lasting change |
| [Coaching journal](examples/coaching-journal.md) on the calendar | One entry per week, up to 2,000 characters. The coach reads the latest relevant entry from the past six weeks. | When you approve a weekly handoff |
| Assistant's scheduler | Daily and weekly prompts, timezone and timing | When you change tasks or move to another assistant |

Once installed, coaching works from Intervals.icu without GitHub access. Install the updated task prompts once if you used the earlier templates. They read the installed engine on each run. If a release changes a task prompt itself, update that task separately. To try another assistant, [resume from the calendar](install.md#switch-assistants).

## Detailed setup and optional schedules

1. **Check your ride data.** Open a recent ride in Intervals.icu and confirm it came directly from a connected source such as Garmin Connect or Zwift. This coach can’t use Strava API data for training analytics under Strava’s terms. [Intervals.icu settings](https://intervals.icu/settings) · [Strava API Policy](https://www.strava.com/legal/api_policy)
2. **Connect your assistant.** Follow the official setup for your assistant, sign in, and ask “Summarize the latest ride.” Check the answer against your calendar. [Connector guide](https://www.intervals.icu/connector/)
3. **Write your brief.** Start a chat called **My Cycling Coach** and paste the onboarding prompt. Answer the questions, choose any useful companion notes, edit the drafts, then approve the named notes for saving in your Intervals.icu library’s **Coaching file** folder. Pin the chat so it’s easy to get back to after a ride. [Copy the onboarding prompt](onboarding-prompt.md)
4. **Schedule the weekly review.** Pick a time when you usually know what next week looks like. The coach reviews your rides and drafts a week for you to approve. [Set up the weekly automation](weekly-automation.md)
5. **Optional daily check-in.** Pick a time that fits your routine. The coach compares planned and completed training, proposes adjustments when sessions are missed or materially easier or harder than intended, and finds new slots for missed non-negotiable sessions where feasible. It also asks for missing perceived exertion (RPE) ratings. [Set up the daily check-in](daily-automation.md)

## Ask your coach anytime

Open **My Cycling Coach** whenever you want feedback. After a race, try “Compare the power on those three climbs.” When plans change, ask “Tuesday’s race is off. Could Monday work for intervals?” The weekly automation is optional.

You can tune your coaching rules any time as your training evolves. Try “Keep Thursdays under an hour during race season” or “Lead each review with the one session worth changing.” The weekly digest also asks what worked and what could improve. You can make a one-week adjustment or approve a lasting change to your coaching brief.

## Examples

Open **My Cycling Coach** and ask about a ride, a race, or the week ahead. Include the detail that matters for the decision, such as a tired pair of legs or a Saturday group ride you want to keep.

**Week in review** · “Compare this week with last week. Which ride tells us the most about whether to build or ease off?”

![Weekly digest showing training totals, cycling TSS, fitness, fatigue, form and a recovery trend](images/weekly-digest.png)

<details>
<summary><strong>Off-season week</strong> · “Fit Tuesday’s Zwift race and two strength sessions into next week. When should Thursday’s intervals become an easy ride?”</summary>

![Off-season plan with two 40-minute lifts and an easy alternative if fatigue persists during the warmup](images/week-ahead.png)

</details>

<details>
<summary><strong>In-season week</strong> · “Saturday is the fast group ride. How should Thursday change if the commutes feel harder than usual?”</summary>

![In-season plan with two lifts and a reduced Thursday session after repeated difficult warmups](images/week-ahead-in-season.png)

</details>

<details>
<summary><strong>Zwift race pacing</strong> · “Use the last race to suggest a pace for the first two climbs and a plan for the finish.”</summary>

![Fictional three-lap Zwift pacing plan with targets for the early climbs, the final climb and the sprint](images/zwift-race-pacing.png)

</details>

<details>
<summary><strong>Post-ride feedback</strong> · “Compare the three climbs in today’s race. Where did power start to drop?”</summary>

![Power comparison across three climbs in a 54-minute Zwift Indoor Race](images/ride-review.png)

</details>

<details>
<summary><strong>Post-ride survey</strong> · “That ride felt like an 8 out of 10. Save the rating. Does tomorrow’s ride still make sense?”</summary>

![A perceived-exertion slider set to eight and feedback about the following ride](images/survey.png)

</details>

[Worked coaching-file example](examples/README.md) · [Workout examples](examples/workouts.md)

## License

Feedback and contributions are welcome. Use fictional examples for reported issues. For a shared change, edit `engine.md` or the plain-text methodology files, bump all three version headings and the engine’s compatibility check together, keep each body within 5,999 characters, refresh `engine.txt` and `copy-engine.html` with `python3 tools/export_engine.py`, rebuild `demo.html` with `python3 tools/export_demo.py` and run the [offline checks and replay](tests/README.md). Keep personal details out of the shared file.

You’re welcome to use, copy, fork, adapt, and share this repo. Keep the copyright and license notice with copies or substantial portions you redistribute. [MIT License](LICENSE)

## Disclaimer

My Cycling Coach iCU is for training guidance. It does not provide medical advice. AI can make mistakes. Use your own judgment when deciding whether a workout or recommendation is right for you.
