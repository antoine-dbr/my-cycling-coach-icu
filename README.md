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
Load My Cycling Coach v4.4 from this exact GitHub commit before reading private data.
https://raw.githubusercontent.com/antoine-dbr/my-cycling-coach-icu/af0e52e48a2934cdd0df06b4ac2661f113d5ffbc/skills/cycling-coach/SKILL.md
Use the GitHub file connector or the exact raw URL. Require all three v4.4 sections in order, end markers 9475a51f6d6b, 44f128ad2908, fa573f37cbbb and the final line “End cycling-coach v4.4”. If the file is incomplete, mismatched or unavailable, explain why and stop. Never send my data to GitHub or save the skill to Intervals.icu.

Keep this check read-only. Read my Intervals.icu Coaching file in full, resolving Athlete profile first if present. Keep personal details in Athlete profile and use neutral keys in other notes. If I have a brief, resume my block from the latest applicable Coaching journal and recent training. Tell me what to do next, why and when to reassess. Otherwise ask one question at a time about my goals, availability and commitments, then draft my personal notes for review.
```

</details>

The coach asks about your goals and available time, then drafts personal notes for you to review. Approve the exact notes before saving them. Already set up? Use the same prompt to resume from your training and latest coaching journal. [More setup and update help](install.md).

## Use it your way

Try asking:

- “I only have 40 minutes tomorrow. What should I do?”
- “Compare the three climbs in today’s ride. Where did I start to fade?”
- “Fit next week around Saturday’s group ride and two strength sessions.”

Tell the coach how you like feedback: brief or detailed, conversational or structured, with tables when they help. Your private coaching preferences stay yours. Make clear whether a change is just for this week or a lasting preference.

The coach plans one week at a time within a four-to-six-week block. It adds work after repeated comparable successes and good recovery, holds steady when evidence is mixed, and eases off when you aren’t recovering. A short weekly journal helps the next chat pick up where you left off. For a peak at a specific race, use a dedicated event plan.

Say **“Coach check-in”** to review recent workouts. The coach asks for missing effort ratings, records only the ratings you give it, and recommends any changes to upcoming training. It asks separately before editing your calendar. On Sundays, the check-in includes a weekly digest without a routine feedback question. You can ask for the digest on other days too.

Change your personal coaching preferences in chat. See [what changed in v4.4](CHANGELOG.md#v44--2026-12-14).

## Your training stays out of GitHub

GitHub supplies the shared coaching instructions. Your profile, preferences, rides and journal stay in Intervals.icu, where your connected assistant reads the data you authorize. This project runs no server collecting your training data. Updating the coach does not require uploading personal records.

Keep private details in your Athlete profile and keep real notes, exports and chat transcripts out of GitHub. [How to share a fictional example safely](sharing.md).

## Try it or learn more

[Try the offline demo](demo.html): download the raw file and open it in a browser. It uses fictional rides and needs no Intervals.icu account.

[Example coaching notes](examples/README.md) · [Workout examples](examples/workouts.md) · [Training science](science/README.md) · [Tests and contribution checks](tests/README.md) · [Maintainer release guide](docs/distribution.md)

Feedback and contributions are welcome; please use fictional examples. You can use, adapt and share this project under the [MIT License](LICENSE).

This is training guidance, not medical advice. AI can make mistakes; use your judgment when deciding whether a workout is right for you.
