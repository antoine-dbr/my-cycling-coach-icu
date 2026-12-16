"""Print a candidate manifest from committed public files; never activate a release."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

# This packaging tool runs only in the maintainer's trusted checkout.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.run_scoring import FILES, ROOT


def manifest(commit):
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Full immutable commit required")
    files = {}
    for path in FILES:
        raw = subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT)
        if raw != (ROOT / path).read_bytes():
            raise ValueError("Working file differs from commit: " + path)
        files[path] = {"bytes": len(raw), "sha256": sha256(raw).hexdigest()}
    source = subprocess.check_output(["git", "show", f"{commit}:skills/cycling-coach/scripts/parameters.py"], cwd=ROOT).decode()
    version, = re.findall(r'^ALGORITHM_VERSION = "([^"]+)"$', source, re.M)
    return {"schema_version": 1, "algorithm_version": version, "commit": commit, "files": files}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True)
    args = parser.parse_args()
    print(json.dumps(manifest(args.commit), indent=2, sort_keys=True))
