# Release notes

List user-visible changes under Unreleased as they land. When publishing, move them to a dated release with any upgrade steps and verification limits.

## Unreleased

- Strength outlines and queue requests use the current equipment and pacing notes before choosing movements, show a realistic elapsed-time budget, and apply saved demonstration preferences on the first reply.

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
