# How the coach reaches an assistant

The rider selects a public release with a short prompt. The assistant reads **one complete file** at an immutable Git commit before reading personal data. The public [skill](../skills/cycling-coach/SKILL.md) contains the engine, training principles and workout methodology. Loading Markdown does not run code. The optional v5 computation protocol below is a separate byte-verified capability, never inferred from Markdown access. Personal overrides, the profile and the approved weekly handoff stay in Intervals.icu. The connected assistant processes both sources. The repository receives no rider records.

## How retrieval fails

- The release check uses a fixed public repository and path. The prompt supplies the commit directly. Interactive chats check the public manifest on main for update offers. A failed discovery leaves the verified active release usable. Scheduled coaching always loads its approved pin.
- If the preferred reader cannot reach GitHub, try the same public revision via the other permitted reader. Reject login pages, excerpts, mixed sections and mismatches. A private workout, identifier, token or note must never enter the request.
- A version and three end markers are useful for readers limited to text. They cannot prove byte integrity. With byte access compare the SHA-256 over exact UTF-8 bytes including the trailing newline. Do not normalize before hashing. Do not trust a checksum supplied only by the downloaded file.
- On failure stop before private reads, report the failed step and skip advice. Never silently fall back to an older library copy, the current main branch or an unverified cache. A rider can explicitly choose a preverified host installation of the identical version. No engine text goes in the Coaching file.
- Every scheduler needs its own [public-only access test](../install.md#test-a-scheduler). A successful probe establishes access for that run. It does not prove the assistant can see Intervals, will follow every instruction or will always reach GitHub.

## Verification records

Current release changes and verification go in [CHANGELOG.md](../CHANGELOG.md). The previous [v4.3 release](https://github.com/antoine-dbr/my-cycling-coach-icu/releases/tag/v4.3) and its pinned documentation preserve earlier verification details. A normal coaching chat does not use a scheduler. For optional scheduled use, verify that host separately before relying on it.

## Working changes before a release

Source changes may be reviewed before publishing a release. Keep the manifest and loader pins on the verified release until its replacement is ready. A review branch may regenerate the draft skill after preserving the exact shipped bytes in `releases/<version>/SKILL.md`; release tests verify that archive against the unchanged live manifest, and candidate tests verify the generated working skill. Offline replays use the working sources so reviewers can try changes without updating a live coach. Release tests still verify the shipped skill’s exact bytes, section hashes and loader agreement. A draft skill in a checkout does not activate a release. Regenerate it with the exporter and review its diff; publishing and switching the loader remain separate approved actions.

## Publish a reviewable release

1. Edit `engine.md` and the two methodology source files. Bump all three version headings together. Preserve rider privacy rules. Run `python3 -B tools/export_engine.py`. Check the generated diff for private data.
2. Commit the public skill first. Publish that commit on a branch or a durable tag. Keep it reachable when merging, since a squash or rebase can discard the commit used by the prompts.
3. Pin that full commit in `release.json` with the byte count and SHA-256 printed by the exporter and the three ordered section_markers from the skill. Update the canonical README start prompt, the public-only check and answer key in the install guide, and the scheduler templates to use the exact commit, version and markers. Do not include answers in the public-only test prompt.
4. Run `python3 -B -m unittest discover -s tests -v` and `python3 -B tools/check_release.py --reads 5`. Check the release through the actual GitHub file tool. When testing optional scheduled use, record that outcome separately; an on-demand release does not require a scheduler. A failed review does not update existing riders.
5. Add dated release notes to the changelog: describe rider-visible changes, upgrade instructions, and what was verified or remains untested. Include user-facing notes with each user-visible change; for unreleased changes, use an Unreleased heading. Commit the pin, notes and templates separately. Preserve the previous templates for rollback. Existing users explicitly approve moving to the new pin and compare the read-back of both task prompts. Never change activation or timing during a release update.

## Optional v5 computation bundle

The engine is a standard-library package in `skills/cycling-coach/scripts/`. The trusted host-side verifier is `tools/run_scoring.py`; the separate public-only fetcher is `tools/fetch_scoring.py`. Neither is a hosted service. Read [execution investigation](scoring-execution.md) before promising any client or live connector integration.

A candidate manifest is generated **after committing code**, preventing a self-referential commit hash. It lists the full immutable script commit, algorithm/schema version and exact byte length/SHA-256 for every allowlisted Python file. It is review metadata, not an active release:

```sh
python3 -B tools/package_scoring.py --commit FULL_CODE_COMMIT > docs/scoring-manifest.candidate.json
```

The packager reads committed Git bytes, rejects uncommitted differences and does not import downloaded modules. Commit the manifest separately. Record its SHA-256 in trusted review/release metadata; a hash stored only next to an unapproved download is not sufficient trust. A branch can move, so retrieval must use the manifest's commit. Keep that code commit reachable if merging later by squash/rebase; do not publish or tag until approved.

For a v5 release, preserve the existing top-level `release.json` skill fields and update them through the established release sequence. Add an optional `computation` object with `manifest` containing the candidate manifest object, and `manifest_sha256` over its exact canonical file bytes (`json.dumps(manifest, indent=2, sort_keys=True) + "\n"`). The script commit may precede the skill/release metadata commit. Old v4 manifests omit `computation` and remain valid. Copy the manifest digest and full code commit into the reviewed loader metadata; executable integrity is mandatory even where text section markers are sufficient for qualitative coaching. Version/algorithm changes require review and the same explicit chat-update approval. A new chat uses the published start prompt; an existing chat does not silently inherit it.

After approving/trusting a manifest, run a synthetic smoke test inside the host. The values below are placeholders supplied by the approved manifest and its trusted digest, never athlete input:

```sh
python3 -B tools/run_scoring.py --manifest docs/scoring-manifest.candidate.json --manifest-sha256 TRUSTED_MANIFEST_SHA256 --commit FULL_CODE_COMMIT < examples/scoring/difficulty.json
```

For public-only distribution testing, the reviewed fetcher can download to a new directory before the same runner verifies and executes it:

```sh
python3 -B tools/fetch_scoring.py --manifest docs/scoring-manifest.candidate.json --manifest-sha256 TRUSTED_MANIFEST_SHA256 --commit FULL_CODE_COMMIT --destination /workspace/verified-coach-bundle
python3 -B tools/run_scoring.py --root /workspace/verified-coach-bundle --manifest docs/scoring-manifest.candidate.json --manifest-sha256 TRUSTED_MANIFEST_SHA256 --commit FULL_CODE_COMMIT < examples/scoring/recommend.json
```

No athlete data enter the fetch step. Do not execute the fetched runner before its bytes are verified by an already trusted host primitive. The runner checks all files, copies only verified Python bytes to an isolated temporary package and passes JSON on stdin. It discards the temporary code after execution. Errors return a qualitative fallback; a failed optional computation does not invalidate an independently verified coaching skill. Failures of the coaching skill itself still block private reads as before.

Run `python3 -B tools/check_release.py --reads 5 --computation` to verify the published skill and all optional computation bytes without executing code. A v4 manifest without `computation` remains valid and reports a qualitative release.

Release checks must cover missing Python, truncated/modified scripts and manifest, same-pin retrieval, runtime metadata, fresh and existing chats, current connector restrictions, synthetic end-to-end outputs and all legacy regressions. Record actual clients tested separately from simulated tests. Never enable a scheduler, merge, publish a release or rewrite a rider's notes as a side effect of packaging.

### Run the verified v5.0 bundle

The committed [candidate manifest](scoring-manifest.candidate.json) and [synthetic results](scoring-candidate-results.json) pin code commit `5648f968b3d17e3fdb5bed1d7ee022b1ee981dab`. Its reviewed manifest digest is `ecd454c1a99eb982ed11246b22d21e4ebc5693954e0504a70e20fa9a0d8c6868`. Once you trust this review/check-out, this is the concrete reproducible invocation:

```sh
python3 -B tools/run_scoring.py --manifest docs/scoring-manifest.candidate.json --manifest-sha256 ecd454c1a99eb982ed11246b22d21e4ebc5693954e0504a70e20fa9a0d8c6868 --commit 5648f968b3d17e3fdb5bed1d7ee022b1ee981dab < examples/scoring/recommend.json
```

This command uses the exact reviewed candidate bundle now referenced by the v5.0 release; its candidate filename and recorded outputs are retained for auditability. Riders use the README start prompt instead. Code changes require a new committed code pin, regenerated manifest, digest and replay record; the candidate-manifest regression deliberately fails stale metadata.

The v5.0 loader pins the coaching skill at `a15723848c25db26b71c6577d03444d3bea912ba` and the unchanged computation code at `5648f968b3d17e3fdb5bed1d7ee022b1ee981dab`. `release.json.computation` embeds the reviewed manifest and digest. Previous v4.8 loader templates and metadata are preserved in `releases/v4.8/`; no existing schedule was changed by publication.
