# Execution investigation and supported integration

v5.0 distributes the verified coaching skill and optional experimental computation metadata through `release.json` and the README start prompt. New copies of scheduler templates also pin v5.0; existing saved schedules are unchanged. `releases/v4.8/` preserves the previous shipped skill, metadata and loader templates for regression checks and deliberate rollback. Existing chats require their normal specific update approval.

## Findings and proof of concept

The repository originally distributes one self-contained Markdown skill generated from `engine.md` and two methodology files. Release metadata records one immutable commit, byte length, SHA-256 and three section markers. The start prompt accepts GitHub file access or an exact raw URL. Update discovery reads `main` but requires a specific rider-approved immutable candidate before switching. Notes and journals stay in Intervals.icu; the existing 2,000-character journal and 5,999-character note limits remain.

A Markdown reader cannot be assumed to have a Python interpreter, byte-accurate downloads, filesystem access or permission to execute. These are separate capabilities. The existing loader can retrieve a Python file as text; that does not import or run it. Text markers are adequate for the established qualitative fallback but **not executable integrity**.

Before implementation, baseline tests passed (34). Public-only tests retrieved the v4.8 pinned skill twice with exact length/hash and fetched `tools/check_release.py` at `89c32fe1dd2a1fd713677c3ef8f15adf45ff4cc3` through the GitHub file connector. The raw Python file was subsequently fetched, compared byte-for-byte by SHA-256 with the trusted local Git object (`7ec68ceaf41b5ee3887e5e7af37cd59e635bf4e07d0a5769b7623cdb2eb1453c`), and its pure validation function executed successfully against synthetic bytes. The selected Cloud environment has Python 3.12.14. Public network reads needed the environment's network permission; this is not evidence every agent sandbox has network access. The standalone scoring runner additionally verifies and stages only allowlisted modules in a fresh temporary directory, using isolated Python and stdin JSON.

## Client capabilities: observe, do not infer

| Host/client path | Observed here | Integration |
| --- | --- | --- |
| Codex selected Cloud environment | Python 3.12.14, filesystem and isolated subprocess execution demonstrated; raw GitHub reads and GitHub file connector demonstrated | Verified bundle + JSON execution works on synthetic data |
| Repository-aware terminal agent with Python ≥3.10 | A supported protocol, not independently tested in a different product | Verify every byte; run self-test in that host before private computation |
| ChatGPT conversational data-analysis environment | Not exercised; account/tools and file transfer vary | Only if that actual session can receive exact bytes, verify hashes and execute Python; otherwise qualitative |
| Claude conversational file/code environment or Claude Code | Not exercised; tool availability and network differ | Same capability check; installed skill instructions alone do not grant execution |
| Gemini conversational client | Not exercised | No Python promise; use qualitative unless a real compatible runtime is demonstrated |
| Text-only, mobile or scheduled assistant | No execution implied by UI or past chat success | Qualitative; test the specific scheduler independently if deliberately enabled |

Official help pages attempted for [ChatGPT data analysis](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt), [Claude file creation](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude), [Gemini file analysis](https://support.google.com/gemini/answer/14903178), and [Intervals connector](https://www.intervals.icu/connector/) were blocked by outbound policy during this work. No claims about those products' current execution availability were inferred from the failed reads. No new subscription, rider installation or API key is required by this project; if the rider's existing client lacks a required capability, qualitative coaching remains fully usable. Existing Intervals account/connector requirements are unchanged.

## Official connector boundary

The **actual registered official MCP tool descriptions available in this session** were inspected without reading athlete records. Server description: “Quote Intervals' figures; never recompute or reclassify them.” `get_activity`: “Quote the numbers as returned; never recompute or derive others.” `get_orientation`: “Quote them as returned and do not convert or derive.”

| Input source | Available information / restrictions | v5 behavior |
| --- | --- | --- |
| `get_activity`, interval/lap detail | Summary, RPE, interval powers and completion-related fields when recorded; missing values unavailable | Qualitative interpretation and quote returned numbers; no derived score |
| `get_orientation` | FTP, zones, sport settings | No conversion/derived scoring from restricted figures |
| Readiness/review/fitness tools | Intervals' wellness, totals, modeled load and reviews | Source of live qualitative coaching; no composite readiness calculation |
| `get_workout_library` | Saved workouts and parsed steps, limited lists | Honor library-first selection, but do not numerically reclassify connector-returned records |
| `get_activity_streams` | Sampled channels; usually about 300 points, up to 1,000, raw samples limited to ≤10-minute windows, per-athlete quotas | Description mentions assistant-derived figures, but this does not clearly authorize bypassing server-wide scoring restrictions. No stream workaround; no sparse-stream reconstruction |
| Strava-sourced data | Activity ID/date only or refused streams | Withheld, not empty and not zero; never recover through another endpoint |
| Coaching file | At most 10 documents, 6,000 characters each returned; project save limit 5,999 | Preferences/journals remain useful; copying restricted numerical records into a note does not grant derivation rights |
| New fictional or independently coach-authored fractional prescription | No restricted record values | Difficulty supported; not athlete progression |
| Athlete-originated observations or independently authorized exports | Only source terms permitting computation and sufficient explicit evidence | Standalone JSON path; keep private data in execution environment, never repository |

This implementation deliberately has **no automatic official-MCP-to-scoring adapter**. It cannot legitimately claim live official connector progression today. Do not ask riders to paste restricted connector results, request a new API key, introduce another MCP server or switch endpoints to evade this. A future explicitly permitted contract can add an adapter after review. Retain qualitative support for all existing coaching actions now.

## Trust and execution protocol

1. Verify the active public coaching skill using the existing release flow before private reads. New computational activation follows the same specific version/update approval, with no extra approval for read-only calculations.
2. Establish actual host Python ≥3.10, filesystem and isolated execution capability. Distinguish GitHub retrieval from execution. If unavailable, continue qualitative coaching.
3. Obtain the approved computation manifest and its independently anchored SHA-256 and full immutable code commit from trusted release metadata. Read metadata as data. A checksum from the downloaded code itself or an unapproved manifest is not a trust anchor. The reviewed runner must come from a trusted checkout/host installation or be byte-verified by host primitives **before executing it**; it cannot bootstrap its own trust.
4. Retrieve only allowlisted public files from that repository and full commit. No redirects, arbitrary paths or athlete values in requests. `tools/fetch_scoring.py` is a public-only optional fetcher; it does not execute, accept athlete data, use credentials or install dependencies. A GitHub connector may instead transfer exact bytes. If reconstruction from text changes bytes, verification fails and coaching falls back.
5. Verify SHA-256 and lengths of **all** modules, including the empty initializer, parameters and runner before import. Stage verified bytes into a fresh package; ignore extra files, symlinks, stale bytecode, environment imports and local shadow modules. Invoke isolated Python (`-I -S -B`) with a fixed bootstrap. Athlete input travels only on stdin, never in code, a shell command, filenames or a GitHub request.
6. Gate input provenance and completeness. Validate JSON and run offline. Check `ok`, algorithm version and returned factors. Do not claim a score when execution or validation failed. Output and input remain ephemeral; the runner writes no athlete files and removes its temporary code directory. Hosts must not persist private stdout in project logs.
7. Apply readiness, commitments and coaching judgment. Preserve normal note/calendar preview and approval. If approved, an existing journal may summarize dated evidence and algorithm/anchor; it is not a new mandatory persistence system.

A digest detects corruption and file substitution relative to the trusted manifest; it does not authenticate a compromised publisher or cure malicious host permissions. Release review and the original trust decision remain necessary. The engine contains no network or credentials. Public-only packaging/fetch tooling is separate from computation.

## Compatibility and scenarios

Fresh v4.8 chat: existing loader, exact verification, ordinary qualitative coaching, no code activation. Existing v4.x chat: offer only an actually released update; “Later”, failed candidate verification and unavailable discovery retain the active pin. Fresh/approved v5 chat: independently test code capability and permitted inputs; show unknown progression for insufficient history without delaying the first useful ride. Python unavailable or hash mismatch: disclose optional scoring unavailable when relevant and continue verified qualitative coaching. Existing notes need no migration or score fields.

The synthetic recommendation JSON demonstrates generation → two post-activity observations with explicit RPE and recovery → progression → next-workout classification. The 12-week replay demonstrates repeated success, a duration build, a scheduling interruption and return without invented decline. Changing reported fatigue to true demonstrates Productive relative challenge with Ease today. Unit/integration tests simulate unavailable execution, corruption, invalid data and read-only behavior. They do not prove live chat instruction compliance, client rendering, or athlete validity.
