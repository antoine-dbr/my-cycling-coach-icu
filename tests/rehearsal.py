"""Local, stateless helpers for the manual coaching rehearsal."""
import argparse
import json
import re
import sys
from tempfile import TemporaryFile

from fixtures import CASES, SEASONS, load_case, week_view

SECTIONS = (
    "Goals and coaching style",
    "Year-round training rules",
    "In-season schedule",
    "Off-season schedule",
    "Post-workout survey",
    "Weekly digest",
)
WEEKS = {f"{season}-{kind}": (season, kind) for season in SEASONS for kind in CASES}
JOURNAL_LIMIT = 2000


def check_journal(body):
    """Check a proposed calendar note without echoing its private contents."""
    if not body.strip():
        raise ValueError("The journal body is empty.")
    if len(body) > JOURNAL_LIMIT:
        raise ValueError(
            f"Journal exceeds {JOURNAL_LIMIT:,} characters by {len(body) - JOURNAL_LIMIT}. "
            "Consolidate the draft and recount."
        )
    return {"characters": len(body), "remaining": JOURNAL_LIMIT - len(body)}


def check_brief(text):
    if len(text) > 5999:
        raise ValueError(f"The brief has {len(text)} characters; maximum 5,999.")
    positions = []
    for i, title in enumerate(SECTIONS, 1):
        heading = rf"^(?:#{{1,6}}[ \t]+)?(?:{i}[.)][ \t]+)?{re.escape(title)}[ \t]*$"
        matches = list(re.finditer(heading, text, re.MULTILINE | re.IGNORECASE))
        if len(matches) != 1:
            raise ValueError(f"Expected one heading for {title}; found {len(matches)}.")
        positions.append(matches[0])
    for i, match in enumerate(positions):
        stop = positions[i + 1].start() if i + 1 < len(positions) else len(text)
        if not text[match.end():stop].strip():
            raise ValueError(f"Empty or out-of-order section: {SECTIONS[i]}.")
    # The temporary library note has no persistent pathname and closes even on error.
    with TemporaryFile(mode="w+b") as note:
        note.write(text.encode("utf-8"))
        note.seek(0)
        saved = note.read().decode("utf-8")
    if saved != text:
        raise ValueError("The local read-back differs from the supplied brief.")
    return {"characters": len(text), "sections": list(SECTIONS), "brief": saved}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("brief", help="validate and read back the exact UTF-8 note from stdin")
    commands.add_parser("journal", help="count the exact proposed journal body from stdin")
    commands.add_parser("weeks", help="list the six fixture cases")
    commands.add_parser("week", help="read a single fixture case").add_argument("name", choices=WEEKS)
    args = parser.parse_args()
    if args.command == "brief":
        result = check_brief(sys.stdin.buffer.read().decode("utf-8"))
    elif args.command == "journal":
        result = check_journal(sys.stdin.buffer.read().decode("utf-8"))
    elif args.command == "weeks":
        result = list(WEEKS)
    else:
        season, kind = WEEKS[args.name]
        result = week_view(load_case(season, kind), kind)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        sys.exit(str(error))
