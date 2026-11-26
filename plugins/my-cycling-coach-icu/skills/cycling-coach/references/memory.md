# Bounded coaching memory

Intervals.icu is the authoritative persistent store. Activities hold completed work, the calendar holds planned work and SICK/INJURED/HOLIDAY periods, and wellness holds reported recovery. The Coaching file is a Library folder of notes, not a general filesystem. Do not copy ride streams, thresholds, or metric histories into it. Store preferences and decision context, with evidence references.

## Three logical notes

Use these names for new notes; existing equivalent notes can remain in place. Find by actual note ID and content, not just a title. Put schema and revision metadata in the body, not a fourth index note.

| New note | Contents | Soft budget |
|---|---|---|
| `1 My Cycling Coach - Profile` | onboarding status, timezone, hours, focused windows, group rides, terrain, indoor rules, optional goals, style | 5,000 characters |
| `2 My Cycling Coach - Current state` | focus and reason, active restrictions/episodes, return stage, temporary changes and expiry, open questions, reference activity IDs, next reassessment | 5,000 characters |
| `3 My Cycling Coach - Recent history` | dated decisions, rationale, observed outcome, evidence IDs for six local calendar weeks including the current week | 5,000 characters |

These budgets include headings and metadata. The connector currently reads at most ten notes with 6,000 characters per note; budgets leave margin. Count all existing notes, including unrelated ones. Never create an eleventh note, overwrite another topic, or delete an unrelated note to make room. If existing equivalents span notes, keep them authoritative instead of creating duplicates; explain capacity and propose consolidation of only appropriate rider-approved content. If any note is truncated, restore/read full content or ask the rider to shorten it before rewriting; never replace a partial read.

The template is a starting structure, not fixed user prose. Unknown fields stay `unknown`. Record user reports as reports and assistant conclusions as interpretations. Each note carries schema version, revision, last-saved timestamp in explicit timezone/UTC, and last-reviewed date. Each active decision/episode includes its own last update, status, source, and next check. A proposed revision number is not saved until confirmed.

## Read and reconcile

Read the relevant notes afresh at entry and before write. Live completed rides/calendar/wellness supersede old copied facts. Current user statements supersede old preferences, but persist changes only through the write flow. Resolve conflicting restrictions explicitly: “I feel better” is not automatically withdrawal of a clinician's restriction. Old notes do not establish present recovery. Expired temporary travel windows no longer constrain future weeks; an illness-event end date never resolves a health episode.

Missing memory: disclose the gap, rebuild context from available native records and rider answers, and propose a new note. Missing memory is not an all-clear. A corrupt/unknown schema is preserved; interpret understandable prose conservatively and propose migration with before/after. No silent reset. Chat history, generated local Markdown, and pending drafts are not durable cross-chat memory.

## Update transaction

1. Read latest notes/IDs and capture revision plus exact before text. Calculate the proposed note sizes and folder capacity. Propose only changed notes; no-op runs do not bump revisions or append duplicate weeks.
2. Show before/after (or clear diff with exact full replacement available). Distinguish profile, coaching interpretation, and active reported restrictions. Explain compaction and anything removed. Get actual approval for the concrete text through the live connector flow.
3. Before confirm, re-read affected notes. If before text/revision changed since preview, merge with the latest content, preserve unrelated updates, and request approval for the refreshed proposal. No compare-and-swap guarantee is assumed. If the connector detects another conflict, repeat reconciliation.
4. Save by returned IDs with actual confirmation tokens as required. Read back each note. Mark only verified notes as saved; an uncertain response requires a read before retry. For partial success, explain which revisions persisted and which are pending, rebase any retry on live notes, and do not roll back another user's change.

The calendar and memory do not commit atomically. Record “proposed,” “approved but not verified,” or “applied” truthfully. If a calendar change failed, the history cannot claim the session was rescheduled. Do not present blanket permission as approval of all future changes.

## Compaction

Keep at most one weekly entry per local ISO Monday key, and retain the current week plus five preceding weeks. A rerun revises that week's entry rather than appending another. Six-week-old entries leave even when there are fewer than six entries. Suggested entry budget: 550 characters; retain source dates/IDs, short decision, rationale, outcome and next check.

Before dropping older entries, promote only still-relevant conclusions and unresolved questions into current state, with supporting dates/IDs and uncertainty. Consolidate duplicate reasoning; remove superseded resolved observations first. Active sickness/injury episodes, clinician restrictions and unresolved recovery questions never expire or disappear because of history compaction, onboarding restart, or a calendar end date. Keep an explicit resolution date/source when an episode is closed.

If protected state cannot fit the budget, stop the write and show a capacity problem; propose tighter phrasing or approved consolidation without losing restrictions. Do not silently truncate, create hidden storage elsewhere, or raise the connector limit. A scheduled run generates the proposed update but performs no write. If approval is skipped, saved memory stays unchanged and its age is visible next time; use live facts and ask about unresolved state.
