# Share rules with a substitute profile

Keep a note named **Athlete profile** in the Intervals.icu Coaching file. It starts with `mode = private`. Use one line per value, such as `club = …`. Rules refer to `{{club}}`. The assistant reads the profile before interpreting the rules. These are plain text conventions for the assistant. Intervals.icu does not expand them or hide the profile from connected assistants.

For a public copy, start with an empty folder. Copy **only** the reviewed rule notes with their keys intact. Add a fictional **Athlete profile** marked `mode = synthetic`. Never stage a real profile, even temporarily. Replacing it in a later commit leaves it in Git history.

## When a preference changes

If a rider changes clubs, update the value of `club` in **Athlete profile**. The rule “Protect the {{club}} group ride” stays untouched. If a new fact needs a new key, review the private value and the keyed rule together. Check the saved text after approval. If a profile is unavailable, leave the value out until the rider resolves it. A pre-existing unconverted note still needs a full review before sharing.

## Prepare an existing set

Paste this into a private chat connected to Intervals.icu.

```text
Prepare my coaching notes for sharing. Work read-only. Read the entire Coaching file, including omitted bodies by name. Stop if incomplete. Leave the shared engine unchanged. Preserve my actual coaching language and training decisions wherever feasible.

Identify private values in names, headings, descriptions and free text. Look for people, clubs, locations, exact schedules, distinctive routes and gear, body measurements, personal anecdotes, dates, links and IDs. Remove details with no coaching purpose. For useful ones propose stable {{lowercase_keys}} and one separate Athlete profile starting with mode = private and key = value lines. Minimize data. Use a terrain description instead of an address. Keep references short and distinguish a one-off exception from a default.

Show a private migration preview, including all edits, counts and unresolved concerns. No writes. Allow at most 10 notes including the profile and any legacy notes and 5,999 characters per body. Check every reference. Do not silently drop notes to fit. I will separately review and request any private saves.

In a separate response when I ask for the public copy, output only named rule bodies with placeholders and a fresh fictional Athlete profile starting with mode = synthetic. Use precisely the required keys. Never output the private mapping, raw notes, change history, journal, calendar, activity data or metadata in that copy. Inspect the entire public result for remaining clues and combinations. If in doubt, hold back the affected text and identify the concern without repeating the value. Do not upload or commit anything.
```

## Before sharing

[Inspect the worked set](examples/shareable/README.md) and run `python3 -B -m unittest discover -s tests` if you maintain a copy in the repository. The checks catch missing or unused keys, extra files in the sample folder and an incorrectly labeled profile. They cannot determine whether a value or a sentence identifies someone.

Review the full text and staged diff, including filenames. A profile swap **reduces identification risk**. Distinctive combinations of habits, targets or wording may still identify a rider. Public GitHub accounts, commit authors and earlier versions can also link material to someone. Use a fully fictional set if that link is unacceptable.

Try the example in a fresh chat without live connections. Ask it to resolve a club ride or a route limit using only the synthetic profile. To adopt someone else's rules, replace the profile privately, confirm each preference and leave unknown values unset. Never apply an example directly to a live calendar.
