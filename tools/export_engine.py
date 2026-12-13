"""Refresh the plain-text Intervals.icu note and the offline copy page."""
from html import escape
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def plain_text(source):
    # The engine uses only level-one and level-two headings and plain paragraphs.
    # Leave the instructions themselves untouched, including symbols like %.
    return re.sub(r"^#{1,2} ", "", source, flags=re.MULTILINE)


def update_page(page, body):
    version = body.splitlines()[0].removeprefix("Cycling coach engine ")
    if not re.fullmatch(r"v\d+\.\d+", version):
        raise ValueError("Expected a versioned engine heading")
    before, start, rest = page.partition('<textarea readonly id="body" spellcheck="false">')
    _, end, after = rest.partition("</textarea>")
    if not start or not end:
        raise ValueError("Missing engine text area in copy-engine.html")
    before = re.sub(r"· v\d+\.\d+", f"· {version}", before)
    before = re.sub(r"· \d+ characters", f"· {len(body)} characters", before)
    return before + start + escape(body) + end + after


if __name__ == "__main__":
    body = plain_text((ROOT / "engine.md").read_text(encoding="utf-8"))
    page = ROOT / "copy-engine.html"
    updated = update_page(page.read_text(encoding="utf-8"), body)
    (ROOT / "engine.txt").write_text(body, encoding="utf-8", newline="\n")
    page.write_text(updated, encoding="utf-8", newline="\n")
    print(f"engine.txt and copy-engine.html · {len(body)} characters")
