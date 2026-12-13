"""Build the public, self-contained skill. No athlete input or network."""
from hashlib import sha256
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/cycling-coach/SKILL.md"
FILES = {
    "Cycling coach engine": "engine.md",
    "Training science principles": "methodology/training-principles.txt",
    "Workout prescription methodology": "methodology/workout-prescription.txt",
}
HEADER = """---
name: cycling-coach
description: Review cycling workouts, plan a training block or decide whether to build, hold or ease with the rider's private Intervals.icu records or a fictional simulation.
---
"""


def notes():
    return {name: (ROOT / path).read_text(encoding="utf-8").removeprefix("# ")
            for name, path in FILES.items()}


def validate(bundle):
    if set(bundle) != set(FILES):
        raise ValueError("Expected all three source sections")
    version = bundle["Cycling coach engine"].partition("\n")[0].split(" ")[-1]
    if not re.fullmatch(r"v\d+\.\d+", version):
        raise ValueError("Invalid engine version")
    for name, body in bundle.items():
        if not body.startswith(f"{name} {version}\n") or not body.partition("\n")[2].strip():
            raise ValueError(f"Missing or mismatched section: {name}")
    return version


def skill_text(bundle):
    version = validate(bundle)
    parts = [HEADER]
    for i, name in enumerate(FILES, 1):
        body = bundle[name]
        stamp = sha256(body.encode()).hexdigest()[:12]
        parts.append(f"# {body.rstrip()}\n\nEnd section {i}/3 · {stamp}\n")
    parts.append(f"End cycling-coach {version}\n")
    return "\n".join(parts)


if __name__ == "__main__":
    raw = skill_text(notes()).encode()
    SKILL.parent.mkdir(parents=True, exist_ok=True)
    SKILL.write_bytes(raw)
    print(SKILL.relative_to(ROOT), len(raw), "bytes", sha256(raw).hexdigest())
