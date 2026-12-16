# Release notes

List user-visible changes under Unreleased as they land. When publishing, move them to a dated release with any upgrade steps and verification limits.

## v4.8 — 2026-12-16

- When the coach asks for post-activity RPE, compatible clients now default to a 1–10 slider with Submit and Skip in the first reply. A typed or spoken number remains available, including when the client can’t return a form response.
- Only explicitly submitted choices can be saved. Untouched defaults and skipped entries stay blank; submitting a rating does not approve calendar changes.

**Upgrade:** In a coaching chat, ask “Check for a coach update for this chat only.” Approve v4.8 there, or copy the new start prompt for a new chat. No schedule changes needed.

**Verification:** Offline tests cover the shipped prompt and fictional single, partial and fallback survey cases. No live client rendering or Intervals.icu writes were tested.

## v4.7 — 2026-12-15

- Show a labeled time-in-zone bar chart in the first reply, with exact values and separate overlapping ranges. Use a line chart for trends and a compact table for lookups, text-only clients, or a tables-only preference.

- Keep a single-number question brief, and never add sweet spot or another overlapping range to zone totals.

**Upgrade:** Ask for a chat-only coach update or use the current README start prompt. No schedule or private preference changes are needed.

**Verification:** 33 automated tests passed, including checks for the packaged presentation rules and six fictional format fixtures. Live chart rendering was not tested.

## v4.6 — 2026-12-15

- Read current strength equipment before choosing exercises, including whether a support or anchor is available.
- Budget the whole session from comparable completion pace, including rounds, both sides, rest and transitions. Optional finishers are extra and never extend a hard stop.
- Show matching demonstrations and form cues on the first outline when requested, including warm-up and optional movements. Queue requests show the workout and still need separate approval for any calendar edit.

**Upgrade:** In the existing coach chat, ask for a chat-only update, or use the current README prompt in a new chat. No changes to private coaching notes or schedules are required.

**Verification:** 32 automated tests passed. Fictional fresh and existing chat rehearsals covered equipment, timing, visual preferences and the missing-profile fallback. They did not test live image rendering, connector calls or calendar writes.

## v4.5 — 2026-12-14

- Removed the HTML demo. Fictional coaching cases and the scoring guide remain available as offline tests.
- One verified start prompt for first-time setup and returning riders. It names the loaded version, separates connection failures from skill failures, and aims to recommend a ride within three rider replies before the optional interview.
- Updates target the current chat by default and link to the current start prompt for future chats. Optional scheduler discovery and migration require a separate request.
- Quick ride questions lead with the decision and ask for missing RPE only when it could change that decision. Full check-ins keep catch-up, explicit Skip and the Sunday digest. An approved journal helps with continuity but does not prove a rider saw a digest.
- When key workouts compete, the coach names which one to protect, which to change first, why, and when to reassess.

**Upgrade:** Ask your existing coach to check for a chat-only update and approve v4.5, or copy the [current start prompt](README.md#set-up-your-coach) into a new chat. No schedule changes are needed.

**Verification:** 28 automated tests passed. Nine [fictional assistant rehearsals](tests/coach-journey-results.md) tested the setup, update and decision paths. The rehearsals did not test live account authorization, persistence across clients, or scheduler behavior.

## v4.4 — 2026-12-14

- **No automation required.** Ask for a coach check-in in chat. It finds completed workouts that still need a rating, asks for your 1–10 effort, and saves only the ratings you submit.
- The coach uses those ratings alongside execution and recovery to recommend what to keep or change next. Calendar changes still require separate approval.
- Sunday check-ins include the weekly digest without a routine “what should I improve?” question. You can request the digest on other days and change personal preferences in chat.
- Check-ins keep guest workouts and unresolved activity ownership out of effort prompts and training decisions, and flag affected weekly totals rather than guessing.
- The README and setup guide now lead with on-demand use. Optional scheduler templates remain available for riders who want them.

**Upgrade:** Ask your existing coach to check for an update and approve v4.4 for the chat only, or use the updated README prompt in a new chat. You don't need to recreate or re-enable any tasks.

**Verification:** Local tests cover the packaged skill, release pins, and offline coaching fixtures. The public skill is verified against its published checksum; live coaching and scheduler behavior are not covered by these tests.

## v4.3 — 2026-12-14

[Previous release notes](https://github.com/antoine-dbr/my-cycling-coach-icu/releases/tag/v4.3): conversational coaching, flexible formatting, and improved verification of the pinned skill and its loader.
