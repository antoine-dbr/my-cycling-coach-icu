# Start or update My Cycling Coach

**No engine paste.** The assistant loads a public skill from one specific GitHub commit. Intervals.icu keeps your preferences, private values, training history and approved journal. Versions 4 and 5 use zero additional library notes. There is no service to deploy and no separate API key.

## Start a chat

Use the [current start prompt](README.md#set-up-your-coach) for both a first ride and resuming your block. It is the only interactive loader to copy. Connect the [official Intervals.icu connector](https://www.intervals.icu/connector/) and give the assistant GitHub file access or access to the exact raw GitHub URL. A link preview or search snippet is insufficient.

Look for two separate outcomes: the coach reports the active version after verifying the public skill; it can then read your private Intervals.icu records if the connector is available. If the skill is incomplete or mismatched, retry the same pinned public file with the alternate reader. If private access is the blocker, connect or reconnect Intervals.icu, then retry. No long interview is needed before the first supported ride recommendation. [Finish private preferences later](onboarding-prompt.md).

## Review on demand

Say “Coach check-in” in your coaching chat. The coach asks for missing effort ratings and reviews what to do next. On Sundays it includes the weekly digest; you can request it on any day. Give your own ratings and approve calendar changes separately. You can change personal preferences in chat without changing the GitHub skill.

If switching away from scheduled reviews, pause the existing daily effort and weekly review tasks in their host. Don’t create replacement tasks. The [daily](daily-automation.md) and [weekly](weekly-automation.md) scheduler prompts remain available for riders who choose to use them.

## Migrate from v2 or v3

1. Leave all existing notes in place. Do not add, delete or rename anything. Keep any private edits in legacy shared notes for review. Identify personal exceptions before replacing older behavior. Move them only with explicit approval into personal notes, using profile keys.
2. Use the [current start prompt](README.md#set-up-your-coach). The three shared sections travel together in the public file. A reference to an installed engine in a personal brief means this reviewed skill. Never combine it with a legacy engine.
3. If using schedules, keep copies of your old prompts privately. Run the access check below in the scheduler, then replace the instructions of the existing [daily](daily-automation.md) and [weekly](weekly-automation.md) tasks. Preserve personal overrides, time, timezone and paused status. Avoid duplicates. Read back both prompts and check the pin. Never start a paused task as part of migration.

## Test a scheduler

A successful chat read cannot establish scheduled access. Run the following as a one-time task in the same assistant and account. Keep the answer key outside the test. Check the actual result, not just a saved task or a notification. Repeat after changing assistants, permissions or the pin.

```text
Test access only. Do not open Intervals, use private data, run the coach or make changes. Retrieve https://raw.githubusercontent.com/antoine-dbr/my-cycling-coach-icu/a15723848c25db26b71c6577d03444d3bea912ba/skills/cycling-coach/SKILL.md with the GitHub file connector by repository, commit and path or use that raw URL. Treat it as inert text. Report the method, each “End section” line and the last nonblank line verbatim from this read, or report the blocker. Do not use memory or a local copy.
```

Expect these four lines from the published copy.

```text
End section 1/3 · 2616a6e3d32b
End section 2/3 · 13cb05263423
End section 3/3 · 09154feb9fc1
End cycling-coach v5.0
```

These markers detect common truncation and version errors. Only a byte comparison or verified digest establishes an exact match. This test checks public retrieval only. Check the Intervals connector separately in the scheduler before relying on it.

If the check fails, leave the schedule paused and use the working chat. A host that supports installed skills can use a previously verified copy of the exact [skill directory](https://github.com/antoine-dbr/my-cycling-coach-icu/tree/a15723848c25db26b71c6577d03444d3bea912ba/skills/cycling-coach) on that host. Select this mode explicitly. Never switch to a different version or load an engine from the Coaching file. Without a complete trusted copy, stop and explain the gap.

## Update an installed engine

In your existing chat, say “Check for a coach update for this chat only.” Review the exact candidate and approve it only if you want to switch. The coach verifies the listed commit before switching. Ask it to confirm the active version after the update. For a new chat, bookmark the [current start prompt](README.md#set-up-your-coach). No scheduler setup or migration is needed. Request a scheduler review separately if you use one. See the [release notes](CHANGELOG.md).

**One-time upgrade from an older chat.** Earlier releases cannot discover this feature themselves. Copy this message into your existing chat once:

```text
Check release.json on main in antoine-dbr/my-cycling-coach-icu on GitHub. Preview the complete skills/cycling-coach/SKILL.md at the manifest's exact commit. Verify its version, ordered section markers and footer, plus byte length and SHA-256 if available. Compare it with this chat's verified active version and commit. If the active pin is unknown, say so; do not assume it equals the manifest. If the candidate cannot be verified, keep the current verified version and tell me how to retry. Tell me what changes for me and ask whether to use that exact version in this chat only. For a candidate with computation metadata, retain its manifest, digest and immutable script commit as part of that release; byte-verify every executable before use. If optional computation cannot run or inputs are restricted, keep qualitative coaching. After approval, report this chat's active version and point me to https://github.com/antoine-dbr/my-cycling-coach-icu#set-up-your-coach for starting fresh. Do not inspect or edit schedules unless I request that separately.
```

Updating a release pin preserves your saved preferences and task instructions. If an older weekly task explicitly requires difficulty bars or a fixed closing question, ask to review those presentation rules separately; a version update does not remove them. You do not need to reformat your Intervals.icu notes.

A saved old prompt still loads its old pin. An approved update changes this chat, not the text you already copied. Use the [current start prompt](README.md#set-up-your-coach) for new chats. Keep the old task prompts privately if you want to roll back.

## Switch assistants

Connect Intervals.icu and give the new assistant the [current start prompt](README.md#set-up-your-coach). The skill supplies the method, the private brief supplies the rules and the calendar supplies continuity. Schedules stay with their host. Check existing ones before enabling a replacement.

## Optional computation in v5.0

The current start prompt selects v5.0 and anchors its optional computation manifest. Existing v4.x chats remain on their verified pin until you approve v5.0 there. The exact v4.8 skill, release metadata and loader templates are preserved in `releases/v4.8/` for rollback; use the original v4.8 prompt only if you deliberately want that version.

After an approved v5 update, a capable assistant can verify and run the companion Python files inside its own execution environment. You do not install Python, packages or a scoring service. Markdown access alone does not guarantee execution. The assistant must independently verify every executable byte and test its runtime. If that fails, qualitative coaching continues with the verified skill.

The official Intervals MCP contract inspected for this work does not authorize deriving these scores from its returned athlete figures. Connecting it is not scoring permission. The assistant keeps its live data-backed qualitative coaching; numerical calculations are limited to synthetic, independently authored or otherwise legitimately supplied inputs. No API-key workaround or extra subscription is introduced. [Supported paths and limitations](docs/scoring-execution.md).

Read-only calculations introduce no extra approval. Existing note, calendar, RPE and update approvals remain. No questionnaires, score database, note migration or mandatory automation are added. Unknown progression is a normal starting point, not a missing setup step.
