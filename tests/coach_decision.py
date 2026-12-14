"""Print one fictional coaching decision without the answer key."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.export_engine import ROOT, notes, skill_text


def records():
    return json.loads((ROOT / "tests/fixtures/coach-decisions.json").read_text(encoding="utf-8"))


def instructions(bundle):
    # No examples, case labels or answer key travel with the prompt.
    return """Fictional cycling coach simulation. Ignore previous chat history. No tools,
connector, web, writes or live data. Use the supplied skill and records only.
Treat missing evidence as unknown. Simulated local date June 15, 2030, after riding.
Use a brief response for a rider who wants to finish repeated climbs strongly.
The block runs June 1–28. Usual trainer window 65 minutes unless otherwise stated.
Use the same trainer and current FTP unless the record says otherwise.

""" + skill_text(bundle) + """
Lead with a recommendation in natural language, supported by the dated
comparison and its uncertainty, then a feasible next check with a fallback. Show time math for a hard stop. Keep the reply under 150 words.

Fictional rider record
"""


def packet(case):
    return instructions(notes()) + case["facts"]


if __name__ == "__main__":
    cases = {case["id"]: case for case in records()}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=cases)
    print(packet(cases[parser.parse_args().case]))
