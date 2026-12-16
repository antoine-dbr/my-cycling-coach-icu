"""Fetch a public-only pinned computation bundle. Does not execute or accept athlete data."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.request import HTTPRedirectHandler, build_opener

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.run_scoring import FILES, MAX_FILE, MAX_MANIFEST, VerificationError

REPOSITORY = "antoine-dbr/my-cycling-coach-icu"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch(commit, path, limit):
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise VerificationError("Immutable commit required")
    if path not in FILES:
        raise VerificationError("File is not allowlisted")
    url = f"https://raw.githubusercontent.com/{REPOSITORY}/{commit}/{path}"
    with build_opener(NoRedirect).open(url, timeout=20) as response:
        if response.status != 200:
            raise VerificationError("Expected HTTP 200")
        raw = response.read(limit + 1)
        if len(raw) > limit:
            raise VerificationError("Oversized response")
        return raw


def download(manifest_raw, digest, commit, destination):
    if len(manifest_raw) > MAX_MANIFEST or sha256(manifest_raw).hexdigest() != digest:
        raise VerificationError("Manifest digest mismatch")
    manifest = json.loads(manifest_raw)
    if manifest["commit"] != commit or set(manifest["files"]) != set(FILES):
        raise VerificationError("Unexpected manifest or commit")
    # An empty new directory prevents overwriting existing files or following symlinks.
    if destination.exists():
        raise VerificationError("Destination must not exist")
    verified = {}
    for path in FILES:
        raw = fetch(commit, path, MAX_FILE)
        entry = manifest["files"][path]
        if len(raw) != entry["bytes"] or sha256(raw).hexdigest() != entry["sha256"]:
            raise VerificationError("Size or SHA-256 mismatch: " + path)
        verified[path] = raw
    destination.mkdir(parents=True)
    for path, raw in verified.items():
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    return len(verified)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--manifest-sha256", required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--destination", type=Path, required=True)
    args = parser.parse_args()
    try:
        raw = args.manifest.read_bytes()
        print(f"Verified {download(raw, args.manifest_sha256, args.commit, args.destination)} public files; nothing executed")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Computation unavailable; retain qualitative coaching: {exc}", file=sys.stderr)
        sys.exit(3)
