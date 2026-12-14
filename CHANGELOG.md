# Release notes

List user-visible changes under Unreleased as they land. When publishing, move them to a dated release with any upgrade steps and verification limits.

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
