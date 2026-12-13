"""Build the plain-text Intervals.icu note from the shared engine."""
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def plain_text(source):
    # The engine uses only level-one and level-two headings and plain paragraphs.
    # Leave the instructions themselves untouched, including symbols like %.
    return re.sub(r"^#{1,2} ", "", source, flags=re.MULTILINE)


if __name__ == "__main__":
    body = plain_text((ROOT / "engine.md").read_text(encoding="utf-8"))
    (ROOT / "engine.txt").write_text(body, encoding="utf-8", newline="\n")
    print(f"engine.txt · {len(body)} characters")
