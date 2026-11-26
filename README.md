# My Cycling Coach ICU

My Cycling Coach ICU is an independent cycling coach built around Intervals.icu. The first version will run as an assistant skill for Intervals.icu Supporters and use the official connector to read each rider’s training. Riders will keep their preferences in their Intervals.icu Coaching file so they can switch assistants and carry their coaching rules with them.

## Development status

The ChatGPT-first skill supports conversational onboarding, coaching style, ad-hoc ride feedback and workout changes, illness/injury recovery, bounded coaching memory, and one combined weekly review/week-ahead automation prompt. Onboarding proactively offers ready-to-copy setup text for the rider's own automation tool, with their delivery time/timezone, or a skip option. The skill does not call scheduling APIs or create diagnostic tasks during setup. There is no custom backend or fixed plan end date.

Focused sessions and group rides are separate commitments. Two focused sessions plus a hard Saturday group ride can mean three hard days; the coach can lighten or drop focused work based on recovery. Intervals.icu activities, wellness, and the calendar hold training facts. The Coaching file holds preferences, current decisions/restrictions, and a rolling six-week history. Its updates require preview and approval; scheduled runs only propose changes.

## Bundled workout library

The skill includes [21 reusable workout templates](plugins/my-cycling-coach-icu/skills/cycling-coach/assets/workout-library.md) spanning recovery, endurance, tempo, sweet spot, threshold, VO2 max and sprints, with 30–120-minute options. Every card includes planned steps, an easier option and a conditional progression. Warmups are 10 minutes for easy sessions and 15 minutes for hard sessions; cooldowns are always 5 planned minutes. Outdoor Garmin intervals use lap-ended warmup/recoveries/cooldown, timed hard efforts, and timed steps within continuous sets. Open steps can extend actual ride time. The [selection guide](plugins/my-cycling-coach-icu/skills/cycling-coach/references/workout-selection.md) connects them to weekly and ad-hoc coaching. Both Markdown files ship in the plugin ZIP; no separate workout package is needed. They are custom-workout source material, not workouts automatically saved to Intervals.icu.

## Develop and package

Python 3.12+ is the only development dependency. From the repository root:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 scripts/build.py
python3 scripts/evals.py list
python3 scripts/evals.py prepare --case partial-onboarding --output /tmp/coach-eval
```

The build writes `dist/my-cycling-coach-icu-0.1.2.zip` plus a SHA-256 checksum. Only the plugin manifest and skill resources ship. Evals, development tools, athlete data, and credentials are excluded.

See [ChatGPT setup](docs/chatgpt-setup.md), [testing](docs/testing.md), and [architecture](docs/architecture.md). A repository marketplace supports desktop development clients. Building a ZIP does not publish a directory listing or establish cloud/mobile/scheduled support.

Start with: “Use My Cycling Coach ICU to set up my coach.”

## Live validation still required

No live athlete records or automation are created by development, building, or installation. Before pilot use, verify Supporter access, refresh the connector's tools and Library permissions, test approved coaching-file persistence in a fresh chat, then manually configure a task from the supplied prompt and test fresh training/memory reads with its Run now control. The recurring instructions are self-contained; an installed skill can enrich them but local files are not required. Copying text is not proof that a task is enabled or unattended access works. Delivery defaults to Sunday at 18:00 in the rider's confirmed IANA timezone, including DST.

ChatGPT is the only v1 target. Other assistants can reuse the coaching references and fixtures with their own adapter, package, and integration validation.

[Intervals.icu connector](https://www.intervals.icu/connector/) · [Coaching file documentation](https://www.intervals.icu/connector/coaching-rules/)
