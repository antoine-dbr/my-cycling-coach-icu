# Illness, injury, and return to training

Maintain explicit unresolved state based on rider reports and clinician instructions. Coaching stages are `unknown`, `active`, `recovering`, `gradual_return`, and `normal_training`; these organize decisions and are not diagnoses, severity scores, or medical clearance. Multiple episodes may coexist. Resolving one does not remove another.

## Capture

Ask only what affects the next decision: what the rider reports, onset/last update, current symptoms or functional limits, whether riding makes it worse, and any clinician-provided restrictions or review requirements. Do not require a diagnosis before respecting a limitation, invent dates, or infer injury from missing rides.

- Calendar: reported SICK/INJURED interval, availability and maximum training time when actually provided. Do not infer medical recovery from its end date.
- Wellness: rider-reported fatigue, soreness, sleep and relevant notes, with supported scales explained.
- Current-state memory: episode ID (local reference), source/date, current stage, active restrictions including exact clinician wording when supplied, response to latest ride, unresolved questions and next check. No full medical dossier.

Prepare concrete changes and use the connector's required confirmations for each store. A casual symptom report is not consent to an inferred diagnosis, an arbitrary calendar span, or blanket future updates. Keep proposal versus verified storage clear, including partial success.

## Decide

If recent state is unresolved or stale, ask for an update before prescribing intensity. On an unattended run, flag it and leave a conservative conditional recommendation rather than assuming recovery. “I feel better” supports a question about return, not automatic removal of a clinician restriction. The event ending, good form, or a strong ride never establishes clearance.

Do not prescribe exercise through concerning acute symptoms; advise medical evaluation as appropriate, and urgent help for potentially emergency symptoms such as chest pain, fainting, or severe breathing difficulty. Avoid diagnosing, medication advice, fixed medical recovery schedules, or claims that HRV/power proves recovery. Defer to the rider's clinician for injury-specific clearance and restrictions.

When the rider's reported status and applicable guidance support return, propose manageable easy work within restrictions and check how it felt during, after and before the next progression. Progress cautiously based on response; no automatic load increments or universal symptom-free-day rules. A successful easy ride does not itself justify a hard group ride. Do not make up missed load.

New/worsening symptoms or pain following a ride prompts reassessment and reduced/stopped work as appropriate, not progression. Escalate for medical advice where needed. Record recurrence as an update to the episode. Explicitly document the source/date when restrictions or an episode are resolved; never invent clinician clearance.

## Retention

Active restrictions, unresolved symptoms and reassessment questions survive six-week compaction and “start over.” Keep them until explicitly updated, even if old. Protect them before retaining ordinary training history. Unknown recovery status is visible; it must not silently become `normal_training` because a date passed.
