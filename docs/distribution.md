# How Coach v4 reaches an assistant

The rider selects a public release with a short prompt. The assistant reads **one complete file** at an immutable Git commit before reading personal data. The public [skill](../skills/cycling-coach/SKILL.md) contains the engine, training principles and workout methodology. No code runs from the download. Personal overrides, the profile and the approved weekly handoff stay in Intervals.icu. The connected assistant processes both sources. The repository receives no rider records.

## What other tools do

| Implementation inspected | What it does | Decision for this coach |
| --- | --- | --- |
| [Anthropic Skills](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/README.md#L18) | Packages instructions and metadata in a skill directory. | Use one portable SKILL.md. Include the method in full so no second fetch is needed. |
| [OpenAI Codex skill installer](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-installer/SKILL.md#L50) | Accepts a repository, path and explicit ref, with a local installation destination. | Identify a version by commit and path. A compatible host can keep an explicitly installed, verified copy. |
| [Vercel skills](https://github.com/vercel-labs/skills/blob/d6a9216cb6f70efaec9906aa923dd4a3d4b1f5a3/README.md#L110) | Records a Git commit and content hash in a lockfile and separates restore from update. | Keep the commit, byte length and SHA-256 in [release.json](../release.json). Upgrade deliberately. |
| [WorkoutContext](https://github.com/agiantwhale/workoutcontext/blob/535ef70f4c6e3ac37c725fedcb9e9de2894e29a5/src/coaching-file.ts#L1) | Recognizes the athlete’s own Coaching file library folder and reads standing rules as notes. | Preserve that convention for private preferences. Do not distribute public logic in those notes. |

These are design comparisons. They do not establish support for any particular scheduler or a guarantee that a chat host will automatically install a skill from a URL.

## How retrieval fails

- The release check uses a fixed public repository and path. The prompt supplies the commit directly. Interactive chats check the public manifest on main for update offers. A failed discovery leaves the verified active release usable. Scheduled coaching always loads its approved pin.
- If the preferred reader cannot reach GitHub, try the same public revision via the other permitted reader. Reject login pages, excerpts, mixed sections and mismatches. A private workout, identifier, token or note must never enter the request.
- A version and three end markers are useful for readers limited to text. They cannot prove byte integrity. With byte access compare the SHA-256 over exact UTF-8 bytes including the trailing newline. Do not normalize before hashing. Do not trust a checksum supplied only by the downloaded file.
- On failure stop before private reads, report the failed step and skip advice. Never silently fall back to an older library copy, the current main branch or an unverified cache. A rider can explicitly choose a preverified host installation of the identical version. No engine text goes in the Coaching file.
- Every scheduler needs its own [public-only access test](../install.md#test-a-scheduler). A successful probe establishes access for that run. It does not prove the assistant can see Intervals, will follow every instruction or will always reach GitHub.

## Retrieval checks for v4.3

On December 14, 2026 all 25 local tests passed. Five independent HTTPS reads of the pinned skill matched the manifest's 24,167 bytes and SHA-256. The GitHub file connector returned blob `26e09b620be834cba984da94fa2dfe37daf591c1`, matching the generated file. A one-time public-only scheduler probe was submitted; no run result was available at publication, so scheduled retrieval remains unverified. No private training data or existing coaching tasks were accessed or changed. The fictional communication cases provide a human scoring guide; these checks do not establish model tone or long-term coaching quality.

## Retrieval checks for v4.2

Five HTTPS reads matched the [v4.2 manifest](https://github.com/antoine-dbr/my-cycling-coach-icu/blob/40c720c/release.json). The GitHub file connector returned the same blob as the generated skill. In a local trial, updating the release references in fictional v4.1 tasks reproduced the published v4.2 daily and weekly prompts while preserving custom text and the paused weekly task. Live scheduler editing and execution were not exercised.

## Retrieval checks for v4.1

Five HTTPS reads of the pinned skill matched the 19,408 bytes and SHA-256 in the [v4.1 manifest](https://github.com/antoine-dbr/my-cycling-coach-icu/blob/9b708cb2d19dce8ff2156e1bed8176bf5b9dbe01/release.json). The GitHub file connector also returned the same Git blob as the generated skill. Scheduled access to this revision is unverified.

## Retrieval checks for v4.0

On December 13, 2026 the [pinned file](https://raw.githubusercontent.com/antoine-dbr/my-cycling-coach-icu/b00b322cfe5ed16289ecc2337fa9b31e89cf726b/skills/cycling-coach/SKILL.md) measured 17,857 UTF-8 bytes. The [v4.0 manifest](https://github.com/antoine-dbr/my-cycling-coach-icu/blob/d1435e18ba07df5ac8555a8bdcbab6241c6192a0/release.json) records its SHA-256. These are short checks from a single environment. They do not measure uptime.

| Surface | Observation | Limit |
| --- | --- | --- |
| GitHub file connector | Five complete reads matched the generated skill. Two more reads using the pins extracted from the daily and weekly task texts matched as well. | Interactive connector calls. Extracting a pin from task text does not test task execution. |
| Raw GitHub | Five of five HTTPS responses matched the size and SHA-256 using `python3 -B tools/check_release.py --reads 5` with network access. The network-restricted shell blocked all five initial attempts. | Access depends on the host's network policy. |
| Wrong revision and partial response | The pre-v4 commit returned 404. Requesting only lines 1–80 returned just one section marker and no release footer. | A text-only check can detect this truncation but cannot exclude all edits. |
| Scheduler | Independent verification required. Use the blind test in the setup guide and check the recorded output. | Neither a submitted test nor a missing result is evidence for or against GitHub access. |

## Working changes before a release

Source changes may be reviewed before publishing a release. Keep the shipped skill, manifest and loader pins on the verified release until its replacement is ready. Offline demos and replays use the working sources so reviewers can try changes without updating a live coach. Release tests still verify the shipped skill’s exact bytes, section hashes and loader agreement. Regenerate the public skill only when preparing the release below.

## Publish a reviewable release

1. Edit `engine.md` and the two methodology source files. Bump all three version headings together. Preserve rider privacy rules. Run `python3 -B tools/export_engine.py` and `python3 -B tools/export_demo.py`. Check the generated diff for private data.
2. Commit the public skill first. Publish that commit on a branch or a durable tag. Keep it reachable when merging, since a squash or rebase can discard the commit used by the prompts.
3. Pin that full commit in `release.json` with the byte count and SHA-256 printed by the exporter and the three ordered section_markers from the skill. Update the start prompt, installation and scheduler examples, the answer key and task prompts to use the exact commit, version and markers. Do not include answers in the public-only test prompt.
4. Run `python3 -B -m unittest discover -s tests -v` and `python3 -B tools/check_release.py --reads 5`. Check the release through the actual GitHub file tool and in a new scheduler run. Record separate outcomes. A failed review does not update existing riders.
5. Commit the pin and templates separately. Preserve the previous templates for rollback. Existing users explicitly approve moving to the new pin and compare the read-back of both task prompts. Never change activation or timing during a release update.
