# Architecture and decisions

One canonical source lives under `plugins/my-cycling-coach-icu/`. The portable root manifest discovers `skills/cycling-coach/`; its OpenAI extension supplies presentation and setup entry. The repository marketplace points at this source directly. The build includes only the manifest and Markdown runtime resources. No backend, credentials, user data, local athlete files, hooks, or extra MCP server ship.

The official Intervals connector is a separately installed dependency. We do not claim ownership of it, invent a registered server ID, or wrap it in another service. Setup verifies actual tools/permissions. The ChatGPT adapter isolates connection and manual setup guidance; coaching workflows, memory format and eval fixtures can be reused for another host later.

## State

| State | Authoritative location |
|---|---|
| Completed training and RPE/feel | Activities |
| Planned workouts, targets, SICK/INJURED/HOLIDAY | Calendar |
| Reported recovery and device wellness | Wellness records |
| Preferences and style | Profile coaching note |
| Focus, unresolved health episodes, decisions/questions | Current-state coaching note |
| Recent rationale and outcomes | Six-week history coaching note |

Three logical notes target 5,000 characters each, below the current per-note read limit of 6,000 and ten-note folder limit. Existing equivalent/unrelated notes count toward capacity; new notes are not mandatory. Memory never replaces live metrics. Compaction preserves unresolved restrictions and promotes useful conclusions with evidence dates/IDs before expiring older weekly history. The runtime instructions enforce this policy; there is no deterministic server-side memory manager in v1. Model compliance must be evaluated and real connector saves verified.

Writes follow read → concrete preview → actual approval → re-read/reconcile → confirmed write → verification. There is no assumed atomic transaction across calendar, wellness and memory, and no guaranteed compare-and-swap. Partial results and uncertain outcomes stay explicit. Unattended runs are read-only and can leave memory stale until approval; fresh native records still inform the next interaction.

## Weekly dates

The rider manually configures one automation from a ready-to-copy setup prompt, defaulting to Sunday 18:00 in a confirmed IANA timezone. Onboarding does not call host scheduling APIs or create diagnostics. The setup-request wrapper and recurring task instructions are distinct: recurring runs never manage automations. The run prompt is self-contained and reads live memory/data; it can use the installed skill when available without requiring local files. The Sunday digest reviews the week to its cutoff and plans the next Monday–Sunday. A delayed Monday run reviews the completed week and proposes the current week. Repeated runs use one local Monday key; no duplicate history or calendar creation. The adapter documents DST and a Run now check after manual configuration. Prompt delivery, rider-reported creation, and verified execution are distinct persisted states.

## Deferred

Other assistant packages, a shared writable external journal, automatic unapproved memory writes, full plan generation/backends, directory publication, and claims of mobile/scheduled support without tests. A public directory release still needs publisher/listing requirements; the development package is not a reviewed listing.
