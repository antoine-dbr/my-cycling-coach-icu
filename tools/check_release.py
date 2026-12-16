"""Check the pinned skill over HTTPS without an assistant, credentials or private data."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import tempfile
from urllib.request import HTTPRedirectHandler, build_opener

ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = "skills/cycling-coach/SKILL.md"
REPOSITORY = "antoine-dbr/my-cycling-coach-icu"


def release_url(pin):
    if not re.fullmatch(r"[0-9a-f]{40}", pin["commit"]):
        raise ValueError("Need a full immutable commit")
    return f"https://raw.githubusercontent.com/{REPOSITORY}/{pin['commit']}/{SKILL_PATH}"


def check(raw, pin):
    if len(raw) != pin["bytes"] or sha256(raw).hexdigest() != pin["sha256"]:
        raise ValueError("Size or SHA-256 mismatch")
    body = raw.decode("utf-8")
    if not body.endswith(f"End cycling-coach {pin['version']}\n"):
        raise ValueError("Wrong release footer")
    return body


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch(pin):
    with build_opener(NoRedirect).open(release_url(pin), timeout=20) as response:
        if response.status != 200:
            raise ValueError(f"Unexpected status {response.status}")
        return check(response.read(pin["bytes"] + 1), pin)


def check_computation(pin):
    """Optional v5 executable bundle; v4 metadata remains supported unchanged."""
    computation = pin.get("computation")
    if computation is None:
        return "No computation bundle; qualitative release"
    # The release manifest has already been selected through the trusted loader.
    sys.path.insert(0, str(ROOT))
    from tools.fetch_scoring import download
    manifest = computation["manifest"]
    raw = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    with tempfile.TemporaryDirectory(prefix="coach-public-check-") as tmp:
        count = download(raw, computation["manifest_sha256"], manifest["commit"], Path(tmp) / "bundle")
    return f"Verified {count} computation files at {manifest['commit']}; nothing executed"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reads", type=int, choices=range(1, 11), default=1)
    parser.add_argument("--computation", action="store_true", help="Also verify optional v5 script bytes; never execute")
    args = parser.parse_args()
    pin = json.loads((ROOT / "release.json").read_text(encoding="utf-8"))
    print(release_url(pin))
    passed = 0
    for i in range(1, args.reads + 1):
        try:
            fetch(pin)
            print(f"{i} OK · {pin['bytes']} bytes · {pin['sha256']}")
            passed += 1
        except (ValueError, OSError) as exc:
            print(f"{i} FAILED · {exc}", file=sys.stderr)
    print(f"{passed}/{args.reads} exact reads")
    if args.computation:
        try:
            print(check_computation(pin))
        except (ValueError, OSError, KeyError, TypeError) as exc:
            print(f"Computation verification FAILED · {exc}", file=sys.stderr)
            return 1
    return int(passed != args.reads)


if __name__ == "__main__":
    sys.exit(main())
