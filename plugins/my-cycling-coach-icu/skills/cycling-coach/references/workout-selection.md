# Selecting and adapting bundled workouts

Use the [bundled workout library](../assets/workout-library.md) as reusable custom-workout source material. The library ships inside the existing cycling-coach skill; it is not a separate installation or an Intervals.icu Library folder. Generic catalog review/editing does not need athlete access. Personalized selection still requires the connector contract, current profile, restrictions, training, recovery and calendar context.

## Choose a session

1. Read the athlete's actual workout library first. Prefer an appropriate existing workout; honor library-only preferences. Bundled cards count as custom work, so they do not bypass a library-only rule. If no saved workout fits, offer a permitted easy alternative or ask whether custom work is allowed.
2. Choose the purpose from current coaching needs and recent response, then match duration and environment. Include hard group rides/races in hard-day decisions. Do not assign every category each week. Recovery can mean rest, and a long endurance ride can still add substantial fatigue.
3. Read the complete selected card. Use its stable ID and title to identify the source; label adaptations as custom proposals, never as saved library IDs. Use the rider's current relevant FTP without changing settings or estimating a new threshold. Do not confuse the card ID with a connector workout ID.
4. Confirm suitable terrain for uninterrupted efforts. For sprints, confirm safe surroundings/equipment and rider comfort before prescribing maximal work. For VO2 work, favor repeatable execution over chasing a percentage. Explain stimulus changes when substituting shorter outdoor intervals.

## Fit the time budget

The standard cards cover 30–120 planned minutes, including warmup, every recovery and cooldown. All generated/adapted workouts must have exactly 10 minutes of planned warmup for easy recovery/endurance or 15 minutes for hard sessions (tempo, sweet spot, threshold, VO2 max and sprints), and exactly 5 minutes of planned cooldown. Classify mixed sessions as hard if they contain tempo-or-harder work. Outdoor lap-ended steps may take longer in practice. Count access/commuting within the available window, without double-counting riding already used for warmup or cooldown. Use the explicit 120-minute long-endurance variant when appropriate, not as an automatic progression from 90 minutes.

For longer windows, add easy endurance at 60–65% FTP before cooldown, without increasing the main work, up to 120 minutes total. Recovery cards stay at 45–55%; do not extend them merely to fill available time.

For shorter windows, remove easy filler first. Then reduce whole repetitions/sets and the corresponding between-repeat recoveries while preserving useful recovery and the card's warmup/cooldown. If the remaining workout no longer supplies its intended stimulus, choose another template or easy endurance. Never compress a hard card to 30 minutes by deleting its preparation. Rest or a shorter easy ride is valid when even a 30-minute card does not fit; the library's coverage is not a minimum training requirement.

For repeated intervals, duration is warmup + work repetitions + between-repeat recoveries + between-set recoveries + easy filler + cooldown. Do not double-count a set break as both a repetition recovery and a set recovery. In 30/30s every pair includes its off portion. For over-unders count every under and over inside each block. Sprint seconds count too. Produce explicit ordered steps and verify the sum for every adaptation; the base card's printed total does not carry over automatically.

## Progress or reduce

Use execution, rider-reported effort and recovery, relevant live data and upcoming commitments. No automatic weekly escalation, progression during unresolved illness/injury, or catch-up work. Repeat a useful reference session before progressing; change one variable at a time, normally work duration or repetitions before intensity. A longer ride is itself a load increase. The card's progression is an option, not a prescription.

Use the card's easier alternative when appropriate, with a fully recalculated duration. If reducing fatigue is the goal, do not automatically replace all removed hard minutes with extra riding. Present one recommendation, its purpose, total time, complete targets and an easier/rest alternative.

## Execution controls and required checks

Follow the [outdoor Garmin guide](outdoor-workouts.md) when generating outdoor intervals: lap-ended warmup, recoveries between efforts/sets, and cooldown; timed hard efforts and timed portions within 30/30, over-under and tempo-wave sets. Keep indoor transitions timed. Check both duration arithmetic and these end conditions for every new or adapted workout before preview/write. Outdoor totals are estimates. If an existing saved workout violates the timing/control rules, do not schedule it unchanged as a compliant match: choose another or propose a permitted custom adaptation; preserve library-only and locked-plan rules.

## Outputs and persistence

Convert a selected/adapted card to the currently supported connector workout language only when preparing an individual workout. Do not invent connector syntax, watts, saved IDs or planned-load figures. Show the concrete proposal and follow existing preview, approval, re-read and verification rules before any calendar or Library write. An unchanged athlete-library workout uses its real ID.

Weekly scheduled runs remain read-only. If the skill resources are available, load the bundled library and this guide. If unavailable, say the bundled catalog is unavailable and use accessible saved workouts or transparently described custom recommendations when permitted; never claim to have read or selected an unseen card. Deployment or installation on a mobile client is not established merely by building this package.

Before preview/export, apply the [prescription validation checks](prescription-validation.md), including rider-specific continuous effort limits and return times. Use repository preflight when available; never claim it ran on a host without those tools.
