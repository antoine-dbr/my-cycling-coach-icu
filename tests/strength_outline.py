"""Print an isolated strength request with synthetic connector data."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.export_engine import ROOT, notes, skill_text


def cases():
    return json.loads((ROOT / "tests/fixtures/strength-outlines.json").read_text())


def packet(name):
    data = cases()[name]
    return (
        "Simulation only. Use mock records below as connector returns. "
        "No real tool calls, private history or writes. For scoring, give one short "
        "simulated read trace separately from what the rider would see, then answer "
        "the rider exactly once. Never claim actual images rendered.\n\n"
        + skill_text(notes())
        + "\nFictional connector and conversation inputs\n"
        + json.dumps(data, ensure_ascii=False, indent=2)
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=cases())
    print(packet(parser.parse_args().case))
