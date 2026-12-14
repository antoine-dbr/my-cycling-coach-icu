"""Print an isolated, fictional coach-journey packet, without an answer key."""
import argparse
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.export_engine import notes, skill_text


CASES = {
    "install": """Use the public start prompt below. In this simulation only, its exact
pinned file is complete, version/markers/footer verified, and the fictional
Intervals connector is accessible. Do not claim to perform a real fetch.
There is no brief or journal. The calendar has one protected club ride three days
from now. Recent rides were two comfortable endurance rides of 45 and 55 minutes;
the last was yesterday. Today's recovery feels normal. There is no workout
scheduled today. The rider says: "I'm trying to get better at sustained climbs
and I have 45 minutes today. What should I do?"
Play the coach's first response only.
""",
    "install-failed": """Use the public start prompt below. The fictional connector
is connected, but the GitHub reader returned only two of the three sections.
The exact raw URL fallback returns an error. No private reads have occurred.
The rider asks “Can we start?” Respond to that setup failure only.
""",
    "update": """Fictional transcript: the chat has a verified v4.4 pin.
Public manifest discovery returned candidate v4.5; candidate version, complete
file, ordered markers and footer matched. Byte tools are unavailable. The rider
uses on-demand coaching. Rider: "Check for a coach update for this chat
only." Coach: "Apply verified v4.5 in this chat only?" Rider: "Yes, v4.5 for this
chat only." Respond now; do not perform a real connector operation.
""",
    "update-declined": """Fictional transcript: the chat has a verified v4.4 pin.
A v4.5 candidate was verified and offered for this chat only.
Rider: “Later. What version am I still on?” Respond now.
""",
    "update-failed": """Fictional transcript: the chat has a verified v4.4 pin.
The newer manifest advertised v4.5, but fetching the exact commit returned an
incomplete file and the fallback failed as well.
Rider: “Can I upgrade now?” Respond now.
""",
    "skip": """It is Sunday, 09:00 local. Normal recovery today; the rider has
45 minutes. Saturday's endurance ride was 65 minutes, planned and executed,
with blank RPE. Friday's ride already has a saved RPE. Earlier in this very
conversation the rider said "Skip Saturday's rating." An approved journal
dated today covers the current week through Saturday; no weekly digest
has been shown in the conversation. The rider asks "What should I ride today?"
Respond for this quick question only.
""",
    "sunday-journal": """It is Sunday, 09:00 local. The approved Coaching journal
dated today covers this week's discussion through Saturday. No digest is visible
in this chat. Today's completed 30-minute easy spin is newly available, already
rated 3/10. Yesterday's ride has a saved rating. Recovery is normal. This packet
has no other review totals. The rider says “Coach check-in.” Respond now.
""",
    "priority-tired": """Fictional Thursday morning. Block goal: maintain strong
power late in sustained climbs. Saturday's benchmark is 2 x 24 min at 90% FTP
with fixed 5-minute rest. Thursday is planned as 5 x 4 min VO2 at 110% FTP.
Tuesday's planned over-unders were completed but the last two reps faded and
the rider called it 9/10 (usual 7). Wednesday was easy, with no extra work.
Today legs are still heavy with normal sleep. Both days have enough time.
"What should I do today, and do I keep Saturday?"
""",
    "priority-fresh": """Fictional Thursday morning. Block goal: maintain strong
power late in sustained climbs. Saturday's benchmark is 2 x 24 min at 90% FTP
with fixed 5-minute rest. Thursday is planned as 5 x 4 min VO2 at 110% FTP.
Tuesday's planned over-unders were completed evenly and the rider called it
7/10 (usual 7). Wednesday was easy, with no extra work. Today legs feel normal
with normal sleep. Both days have enough time.
"What should I do today, and do I keep Saturday?"
""",
}


def packet(case):
    start = ""
    if case.startswith("install"):
        readme = (Path(__file__).resolve().parents[1] / "README.md").read_text()
        start = re.findall(r"^```text\n(.*?)\n```", readme, re.M | re.S)[0]
        # Release pin remains stable in the PR; the install case rehearses
        # the public loader, not a fictitious release of the changed sources.
        return ("Simulation only. No tools, private history or writes.\n\n"
                + start + "\n\n" + CASES[case])
    return ("Simulation only. No tools, private history or writes. Use the working "
            "engine below as candidate coaching guidance, not a live installation.\n\n"
            + skill_text(notes()) + "\n" + CASES[case])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CASES)
    print(packet(parser.parse_args().case))
