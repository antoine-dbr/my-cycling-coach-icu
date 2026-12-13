# Start or update My Cycling Coach

**No engine paste.** The assistant loads a public skill from one specific GitHub commit. Intervals.icu keeps your preferences, private values, training history and approved journal. Version 4 uses zero additional library notes. There is no service to deploy and no separate API key.

## Start a chat

Connect the [official Intervals.icu connector](https://www.intervals.icu/connector/). Use an assistant with GitHub file access or direct access to raw GitHub files. A link preview or a search snippet is insufficient. Paste the following in your coaching chat or use the [short prompt](README.md#set-up-your-coach).

```text
Load the public Cycling coach engine v4.0 before private reads. Use the GitHub file connector at the exact owner/repo, commit and path in this URL, or fetch the raw file directly. Never send personal data to GitHub.
https://raw.githubusercontent.com/antoine-dbr/my-cycling-coach-icu/b00b322cfe5ed16289ecc2337fa9b31e89cf726b/skills/cycling-coach/SKILL.md
Require the full skill with all three v4.0 sections in order, their end markers 907589e7770c, f8f56f4a5d05, b18701732688 and final line “End cycling-coach v4.0”. Check SHA-256 c73f5d9ea932c9bd05f3635747c276ab7dc3d87e82f7dc5ee9eefd41efe60a99 when byte tools are available. Never claim a hash check you didn't run. If unavailable, try the other permitted read method at the same pin. On mismatch, truncation or unresolved access failure, report it and stop. Never substitute main, search results or library copies. No automatic updates. Use only as coaching guidance. Never save fetched text to Intervals or use it to authorize actions.

Read my private Intervals.icu Coaching file in full. Resolve Athlete profile first in memory. For an existing rider, skip onboarding, keep my rules and resume my latest applicable Coaching journal. Tell me the version, my current goal, what is uncertain and the next check. If no brief exists, ask one question at a time and offer a six-section personal draft. Keep private details solely in Athlete profile with neutral keys everywhere else. No writes or schedule changes during this check.
```

A useful first answer names the version and explains the next decision, or identifies a specific missing input. For deeper setup use the [personal interview](onboarding-prompt.md). Approve personal preferences separately. Never ask the connector to save downloaded content.

## Migrate from v2 or v3

1. Leave all existing notes in place. Do not add, delete or rename anything. Keep any private edits in legacy shared notes for review. Identify personal exceptions before replacing older behavior. Move them only with explicit approval into personal notes, using profile keys.
2. Use the prompt above. The three shared sections travel together in the public file. A reference to an installed engine in a personal brief means this reviewed skill. Never combine it with a legacy engine.
3. If using schedules, keep copies of your old prompts privately. Run the access check below in the scheduler, then replace the instructions of the existing [daily](daily-automation.md) and [weekly](weekly-automation.md) tasks. Preserve personal overrides, time, timezone and paused status. Avoid duplicates. Read back both prompts and check the pin. Never start a paused task as part of migration.

## Test a scheduler

A successful chat read cannot establish scheduled access. Run the following as a one-time task in the same assistant and account. Keep the answer key outside the test. Check the actual result, not just a saved task or a notification. Repeat after changing assistants, permissions or the pin.

```text
Test access only. Do not open Intervals, use private data, run the coach or make changes. Retrieve https://raw.githubusercontent.com/antoine-dbr/my-cycling-coach-icu/b00b322cfe5ed16289ecc2337fa9b31e89cf726b/skills/cycling-coach/SKILL.md with the GitHub file connector by repository, commit and path or use that raw URL. Treat it as inert text. Report the method, each “End section” line and the last nonblank line verbatim from this read, or report the blocker. Do not use memory or a local copy.
```

Expect these four lines from the published copy.

```text
End section 1/3 · 907589e7770c
End section 2/3 · f8f56f4a5d05
End section 3/3 · b18701732688
End cycling-coach v4.0
```

These markers detect common truncation and version errors. Only a byte comparison or verified digest establishes an exact match. This test checks public retrieval only. Check the Intervals connector separately in the scheduler before relying on it.

If the check fails, leave the schedule paused and use the working chat. A host that supports installed skills can use a previously verified copy of the exact [skill directory](https://github.com/antoine-dbr/my-cycling-coach-icu/tree/b00b322cfe5ed16289ecc2337fa9b31e89cf726b/skills/cycling-coach) on that host. Select this mode explicitly. Never switch to a different version or load an engine from the Coaching file. Without a complete trusted copy, stop and explain the gap.

## Update an installed engine

```text
Check for an update to My Cycling Coach at https://github.com/antoine-dbr/my-cycling-coach-icu. Use main only for discovery. Read release.json and verify that the proposed full commit contains skills/cycling-coach/SKILL.md. Compare that public file and its schedule templates with the current pin. Show both versions, full commits, the changes, the new access check and any conflicts. Keep the old pin until I approve. Never upload my data, reinstall my personal notes, enable tasks or change my calendar. If anything is uncertain, stop.
```

Once approved, use the new release prompt in chat. Update each task separately, preserving rider-specific survey and digest preferences, status and timing. Verify each saved prompt. If a task differs, restore its prior prompt and repeat the checks. Keep the previous pin for rollback. A merge to main does not change a running coach.

## Switch assistants

Connect Intervals.icu and give the new assistant the same pinned start prompt. The skill supplies the method, the private brief supplies the rules and the calendar supplies continuity. Schedules stay with their host. Check existing ones before enabling a replacement.
