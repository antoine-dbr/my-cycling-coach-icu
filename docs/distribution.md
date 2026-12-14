# How Coach v4 reaches an assistant

The rider selects a public release with a short prompt. The assistant reads **one complete file** at an immutable Git commit before reading personal data. The public [skill](../skills/cycling-coach/SKILL.md) contains the engine, training principles and workout methodology. No code runs from the download. Personal overrides, the profile and the approved weekly handoff stay in Intervals.icu. The connected assistant processes both sources. The repository receives no rider records.

## How retrieval fails

- The release check uses a fixed public repository and path. The prompt supplies the commit directly. Interactive chats check the public manifest on main for update offers. A failed discovery leaves the verified active release usable. Scheduled coaching always loads its approved pin.
- If the preferred reader cannot reach GitHub, try the same public revision via the other permitted reader. Reject login pages, excerpts, mixed sections and mismatches. A private workout, identifier, token or note must never enter the request.
- A version and three end markers are useful for readers limited to text. They cannot prove byte integrity. With byte access compare the SHA-256 over exact UTF-8 bytes including the trailing newline. Do not normalize before hashing. Do not trust a checksum supplied only by the downloaded file.
- On failure stop before private reads, report the failed step and skip advice. Never silently fall back to an older library copy, the current main branch or an unverified cache. A rider can explicitly choose a preverified host installation of the identical version. No engine text goes in the Coaching file.
- Every scheduler needs its own [public-only access test](../install.md#test-a-scheduler). A successful probe establishes access for that run. It does not prove the assistant can see Intervals, will follow every instruction or will always reach GitHub.

## Verification records

Current release changes and verification go in [CHANGELOG.md](../CHANGELOG.md). The previous [v4.3 release](https://github.com/antoine-dbr/my-cycling-coach-icu/releases/tag/v4.3) and its pinned documentation preserve earlier verification details. A normal coaching chat does not use a scheduler. For optional scheduled use, verify that host separately before relying on it.

## Working changes before a release

Source changes may be reviewed before publishing a release. Keep the shipped skill, manifest and loader pins on the verified release until its replacement is ready. Offline demos and replays use the working sources so reviewers can try changes without updating a live coach. Release tests still verify the shipped skill’s exact bytes, section hashes and loader agreement. Regenerate the public skill only when preparing the release below.

## Publish a reviewable release

1. Edit `engine.md` and the two methodology source files. Bump all three version headings together. Preserve rider privacy rules. Run `python3 -B tools/export_engine.py` and `python3 -B tools/export_demo.py`. Check the generated diff for private data.
2. Commit the public skill first. Publish that commit on a branch or a durable tag. Keep it reachable when merging, since a squash or rebase can discard the commit used by the prompts.
3. Pin that full commit in `release.json` with the byte count and SHA-256 printed by the exporter and the three ordered section_markers from the skill. Update the canonical README start prompt, the public-only check and answer key in the install guide, and the scheduler templates to use the exact commit, version and markers. Do not include answers in the public-only test prompt.
4. Run `python3 -B -m unittest discover -s tests -v` and `python3 -B tools/check_release.py --reads 5`. Check the release through the actual GitHub file tool. When testing optional scheduled use, record that outcome separately; an on-demand release does not require a scheduler. A failed review does not update existing riders.
5. Add dated release notes to the changelog: describe rider-visible changes, upgrade instructions, and what was verified or remains untested. Include user-facing notes with each user-visible change; for unreleased changes, use an Unreleased heading. Commit the pin, notes and templates separately. Preserve the previous templates for rollback. Existing users explicitly approve moving to the new pin and compare the read-back of both task prompts. Never change activation or timing during a release update.
