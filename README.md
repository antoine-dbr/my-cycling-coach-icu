# My Cycling Coach iCU

**Does tomorrow’s workout still make sense after today’s ride?** Ask your AI assistant to compare what you planned with what you did, check how you’re recovering and suggest what to keep or change.

My Cycling Coach uses your private Intervals.icu records and one versioned coaching skill from GitHub. It’s built for club riders balancing group rides, indoor races, strength work and long days in the hills. You can use it in chat or schedule check-ins. There’s no code to run or coaching engine to paste into Intervals.icu.

**Coach v4.2 can offer updates during an ordinary coaching chat.** A scheduled ChatGPT task successfully retrieved the earlier v4.0 skill from GitHub. That test covered the public file only. We’re still evaluating how reliably scheduled check-ins read training data and follow up over time.

[Set up your coach](#set-up-your-coach) · [How privacy works](#your-training-stays-out-of-github) · [Try a fictional ride](#try-the-coach-in-three-minutes)

## How the coach adjusts your training

- **After a ride**, the coach compares your key efforts with the plan using power, cadence, perceived effort and recovery. If a recording is missing, it asks what happened before assuming you skipped a session.
- **Between workouts**, the daily check-in looks 48 hours ahead. If a group ride was harder than expected, the coach can suggest an easier day, protect a strength session and say when to reassess.
- **Each week**, the coach recommends whether to build, hold or ease off. It plans one week at a time within a four-to-six-week block. A short journal entry records what to check next so a new chat can pick up where you left off.

For example, suppose your cadence held steadier on the last of three climbs, but you rested longer between efforts. Did your endurance improve? The longer rests could explain the difference. The coach would hold the workload steady and suggest repeating the original rests when fresh. If you can repeat the improvement and recover well, it might lengthen one climb while keeping power the same.

[See the journal for this example](examples/coaching-journal.md) · [How the coach assesses a rider](methodology/assessment.md) · [Training science and its limits](science/README.md)

The coach supports year-round training. If your main goal is to peak for a specific race, use a dedicated plan with a progression and taper timed to that event.

## Your training stays out of GitHub

**You can use and update the coach without uploading any personal data to GitHub.** GitHub supplies the shared coaching instructions. Your rides, coaching notes and calendar live in Intervals.icu. The AI assistant you connect reads the data you authorize through the official connector. This project runs no server that collects your training data.

Keep personal details in an **Athlete profile** note in Intervals.icu. For example, a rule can say “Protect the `{{club}}` group ride.” Your coach looks up the club name in your profile. If you change clubs, only the profile needs to change.

**Sharing is optional.** Keep your real profile, ride exports, journal and chat transcripts out of commits and GitHub issues. If you want to share your rules, [make a copy with a fictional profile](sharing.md) and check it for identifying details such as routes and schedules. [See a worked example](examples/shareable/README.md).

## Set up your coach

1. **Check your data.** You’ll need an Intervals.icu Supporter account, a power meter or smart trainer that measures power, and a current cycling functional threshold power (FTP) setting. The coach prescribes power as a percentage of FTP. Open a recent ride and check that it synced directly from a source such as Garmin Connect or Zwift. The coach can’t use Strava API data for training analytics under [Strava’s API policy](https://www.strava.com/legal/api_policy). [Check your sources](https://intervals.icu/settings).
2. **Connect your assistant** using the [official Intervals.icu MCP connector](https://www.intervals.icu/connector/). Your assistant also needs to be able to read a complete file through the GitHub connector or a raw HTTPS link.
3. **Paste this prompt into a chat** called **My Cycling Coach**. Use the same prompt for your first session and whenever you start a new chat.

```text
Load My Cycling Coach v4.2 from this exact GitHub commit before reading private data.
https://raw.githubusercontent.com/antoine-dbr/my-cycling-coach-icu/7166cfd6c3a1fe3b5b50656fa71c6a14e0740b58/skills/cycling-coach/SKILL.md
Use the GitHub file connector or the exact raw URL. Require all three v4.2 sections in order, end markers 3f90aaca4324, 109d24cc17c2, 45c02ccfa2c7 and the final line “End cycling-coach v4.2”. If the file is incomplete, mismatched or unavailable, explain why and stop. Never send my data to GitHub or save the skill to Intervals.icu.

Keep this check read-only. Read my Intervals.icu Coaching file in full, resolving Athlete profile first if present. Keep personal details in Athlete profile and use neutral keys in other notes. If I have a brief, resume my block from the latest applicable Coaching journal and recent training. Tell me what to do next, why and when to reassess. Otherwise ask one question at a time about my goals, availability and commitments, then draft my personal notes for review.
```

**New rider?** Review the draft in the same chat. When you’re ready, approve the specific notes you want saved in your Intervals.icu library’s **Coaching file** folder. The [longer interview](onboarding-prompt.md) is optional. You can add [starter workouts](examples/workouts.md) to your library later.

**Returning rider?** On your first review and once a week after that, the coach checks for a newer release. If it finds one, it explains the change and asks whether to update this chat and your existing daily or weekly check-ins. You can say “yes”, choose just the chat, or say “later”. Chats on v4.1 or earlier need the [one-time update message](install.md#update-an-installed-engine) to get this behavior. Check the coach’s next recommendation against your calendar. If there’s no journal yet, the coach can suggest a provisional next step from recent training.

**Upgrading from v2 or v3?** Leave your existing notes in place. [Migrate without copying files](install.md#migrate-from-v2-or-v3) · [Upgrade or roll back](install.md#update-an-installed-engine)

## Optional daily and weekly check-ins

Start with the [one-time scheduler test](install.md#test-a-scheduler). Check the returned lines against the guide, then confirm the scheduler can read Intervals.icu separately. Access in chat doesn’t guarantee access in a scheduled task. If either check fails, keep using chat while you resolve it.

- [Daily effort check-in](daily-automation.md) asks for missing effort ratings and flags changes that could affect your next workout. It can stay quiet when there’s nothing to act on.
- [Weekly review](weekly-automation.md) compares this week with last week and drafts the next seven days around your availability, recovery and commitments.

Scheduled reviews are read-only. Reply in chat to save ratings or approve changes. Approve the journal entry separately from the training plan. If you already have check-ins, update them in place to avoid duplicates.

## What moves with you

| Where | What belongs there | When it changes |
| --- | --- | --- |
| [Public skill](skills/cycling-coach/SKILL.md) on GitHub | Coaching method, assessment, workout design | When you approve a new commit |
| Athlete profile in Intervals.icu | Private values such as club name, schedule and route limits | When your circumstances change |
| Personal brief and optional companion notes | Goals, coaching rules, preferred feedback and references to profile keys | When you approve a lasting change |
| [Coaching journal](examples/coaching-journal.md) on the calendar | One entry per week, up to 2,000 characters. The coach reads the latest relevant entry from the past six weeks. | When you approve a weekly handoff |
| Assistant's scheduler | Daily and weekly prompts, timezone and timing | When you change tasks or move to another assistant |

To switch assistants, connect Intervals.icu and reuse the start prompt. Set up schedules separately on the new assistant. The prompt selects a specific version, so a new GitHub release won’t change your coach until you choose to update. If the skill can’t load, the coach stops before reading your private records. [How the release works](docs/distribution.md)

## Examples

In **My Cycling Coach**, tell the coach when a change is temporary (“I only have 40 minutes tomorrow”) or lasting (“Keep Thursdays under an hour during race season”). You can review and approve lasting changes to your brief.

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

## Try the coach in three minutes

[Download the offline demo](demo.html) using **Download raw file**, then open it in a browser. Change the rests between climbs and watch the decision change. The nine fictional cases include scripted answers and a copy button to try each ride with your own assistant. No Intervals.icu account is needed for the demo.

[Presenter guide](demo/README.md)

## License

Feedback and contributions are welcome. Use fictional examples for reported issues. For a shared change, follow the [release instructions](docs/distribution.md#publish-a-reviewable-release) and run the [offline checks](tests/README.md). Keep personal details out of the skill.

You’re welcome to use, copy, fork, adapt, and share this repo. Keep the copyright and license notice with copies or substantial portions you redistribute. [MIT License](LICENSE)

## Disclaimer

My Cycling Coach iCU is for training guidance. It does not provide medical advice. AI can make mistakes. Use your own judgment when deciding whether a workout or recommendation is right for you.
