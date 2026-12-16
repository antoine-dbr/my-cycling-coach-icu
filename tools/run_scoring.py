"""Trusted host-side verifier/runner. Never use a downloaded runner as its own trust anchor.

No network, credentials or athlete files. Verify all executable bytes before import,
then stage only those bytes in a clean temporary package and pass stdin as data.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = "skills/cycling-coach/scripts/"
MODULES = ("__init__.py", "parameters.py", "models.py", "difficulty.py", "progression.py", "classification.py", "scoring.py")
FILES = tuple(SCRIPT_DIR + name for name in MODULES) + ("tools/run_scoring.py",)
MAX_MANIFEST = 20000
MAX_FILE = 100000
MAX_INPUT = 2_000_000


class VerificationError(ValueError):
    pass


def verified_bytes(root, manifest_raw, expected_hash, commit):
    if not re.fullmatch(r"[0-9a-f]{64}", expected_hash) or sha256(manifest_raw).hexdigest() != expected_hash:
        raise VerificationError("Manifest digest mismatch")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise VerificationError("Immutable 40-hex commit required")
    try:
        manifest = json.loads(manifest_raw)
        if (manifest["commit"] != commit or manifest["schema_version"] != 1
                or set(manifest["files"]) != set(FILES)
                or not re.fullmatch(r"5\.0\.0-experimental\.\d+", manifest["algorithm_version"])):
            raise VerificationError("Unsupported manifest or commit mismatch")
        result = {}
        for name in FILES:
            entry = manifest["files"][name]
            path = root / name
            if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
                raise VerificationError("Unsafe file path")
            with path.open("rb") as f:
                raw = f.read(MAX_FILE + 1)
            if len(raw) > MAX_FILE or len(raw) != entry["bytes"] or sha256(raw).hexdigest() != entry["sha256"]:
                raise VerificationError("Script integrity mismatch: " + name)
            result[name] = raw
        # The running verifier must also be the reviewed version, not an unrelated local tool.
        if result["tools/run_scoring.py"] != Path(__file__).read_bytes():
            raise VerificationError("Running verifier differs from approved bundle")
        return manifest, result
    except (KeyError, TypeError, ValueError, OSError) as exc:
        if isinstance(exc, VerificationError):
            raise
        raise VerificationError("Invalid or incomplete computation bundle") from None


def run(root, manifest_raw, expected_hash, commit, input_bytes, executable=sys.executable):
    manifest, files = verified_bytes(root, manifest_raw, expected_hash, commit)
    if len(input_bytes) > MAX_INPUT:
        raise VerificationError("Input exceeds size limit")
    with tempfile.TemporaryDirectory(prefix="cycling-score-") as tmp:
        package = Path(tmp) / "coach_engine"
        package.mkdir()
        for name in MODULES:
            (package / name).write_bytes(files[SCRIPT_DIR + name])
        # Fixed program; no athlete fields or filenames interpolated into code or shell.
        bootstrap = "import runpy,sys;sys.path.insert(0,sys.argv[1]);runpy.run_module('coach_engine.scoring',run_name='__main__')"
        completed = subprocess.run([executable, "-I", "-S", "-B", "-c", bootstrap, tmp],
                                   input=input_bytes, capture_output=True, timeout=30, check=False)
        if completed.returncode not in (0, 2):
            raise VerificationError("Python execution failed")
        try:
            result = json.loads(completed.stdout)
            if result["algorithm_version"] != manifest["algorithm_version"]:
                raise VerificationError("Algorithm metadata mismatch")
        except (ValueError, KeyError, TypeError):
            raise VerificationError("Invalid computation output") from None
        return completed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--manifest-sha256", required=True)
    parser.add_argument("--commit", required=True)
    args = parser.parse_args()
    try:
        with args.manifest.open("rb") as stream:
            raw = stream.read(MAX_MANIFEST + 1)
        if len(raw) > MAX_MANIFEST:
            raise VerificationError("Manifest too large")
        result = run(args.root, raw, args.manifest_sha256, args.commit, sys.stdin.buffer.read(MAX_INPUT + 1))
        sys.stdout.buffer.write(result.stdout)
        return result.returncode
    except (VerificationError, OSError, subprocess.TimeoutExpired) as exc:
        print(json.dumps({"ok": False, "executed": False, "fallback": "qualitative",
                          "error": {"code": "execution_unavailable", "message": str(exc)}}))
        return 3


if __name__ == "__main__":
    sys.exit(main())
