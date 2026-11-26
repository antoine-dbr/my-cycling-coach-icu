# Coaching-file templates

Drafts only. Replace bracketed fields using verified records/rider answers, keep unknowns explicit, and never save placeholders. All three bodies must fit their 5,000-character soft budgets. Reuse existing equivalent notes and preserve unrelated content. Schema `1`, revision `1` for a new saved note; increment only on verified change. These are plain Markdown Library Note descriptions, not filesystem paths.

## 1 My Cycling Coach - Profile

```markdown
Schema: 1 | Revision: [integer]
Saved at: [ISO timestamp with timezone] | Reviewed: [local date]
Onboarding: [in_progress/complete]
Timezone: [IANA zone/unknown]
Weekly delivery preference: [Sunday 18:00 local by default, or rider-selected time]
Weekly coaching choice: [not_asked/offered/accepted/skipped]
Automation setup: [not_created/prompt_ready/user_reported_created/verified; preserve legacy status when present]
Automation evidence: [source/date; rider-reported task details or actual scheduled-run evidence when known; otherwise explicitly unknown]

Daily delivery preference: [around 18:00 local by default, or rider-selected time]
Daily check-in choice: [not_asked/offered/accepted/skipped]
Daily automation setup: [not_created/prompt_ready/user_reported_created/verified]
Daily automation evidence: [source/date and task details if known; otherwise unknown]

Weekly hours: [range; includes/excludes commuting; variation]
Focused sessions: [number; days; maximum total duration; flexibility]
Group rides: [days; duration; usual intensity; priority]
Other commitments: [relevant constraints]
Outdoor options: [rider-confirmed terrain, uninterrupted effort length, return/recovery, access time, limitations]
Indoor: [platform; library/custom/either; strict rules]
Goal: [all-round default or rider goal]
Style: [detail; explanation; numbers; tone; recommendation/options]
Standing rules: [rider-specific rules]
Unknown essentials: [questions or explicitly none]
```

## 2 My Cycling Coach - Current state

```markdown
Schema: 1 | Revision: [integer]
Saved at: [ISO timestamp] | Reviewed: [local date]

Current focus: [purpose and rationale; source/date]
Active health/recovery episodes: [reported none as of date / unknown / episode records]
- [episode ID]: [reported issue/source/date; stage; last update]
  Restrictions: [reported/clinician wording; source/date; unresolved clearance requirements]
  Recent response: [during/after ride report; activity ID/date]
  Next check: [question/date; no automatic expiry]
Temporary availability: [dated change and expiry]
Open decisions: [proposed/applied, date, rationale, related calendar IDs]
Reference workouts: [activity IDs/dates and what to compare]
Carry-forward conclusions: [interpretation, evidence IDs/dates, uncertainty]
Next reassessment: [what/when]
```

## 3 My Cycling Coach - Recent history

```markdown
Schema: 1 | Revision: [integer]
Saved at: [ISO timestamp] | Reviewed: [local date]
Window: [current ISO Monday and five preceding Mondays]

Week [YYYY-MM-DD Monday] (cutoff [local timestamp]; partial/complete):
Decision/status: [short decision; proposed/applied]
Why/evidence: [rationale; activity IDs/dates or rider report]
Outcome: [reported/observed or not yet known]
Next: [what to reassess]
```

No more than one entry per local Monday key; target 550 characters per entry. Do not store repeated metric tables. Before removing old entries, retain unresolved restrictions/questions and useful dated conclusions in Current state. Exact note changes are shown before any save; confirmation and readback determine which revisions exist.
