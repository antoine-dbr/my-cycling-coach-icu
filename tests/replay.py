"""Print one offline coaching prompt. Only the approved journal crosses chats."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.export_engine import notes, skill_text

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "baseline": ("2030-01-13", "weekly", """
Block agreed Jan 7–Feb 3. Goal: repeat climbs without a late fade.
Jan 12 trainer, three 10-minute climbs at 205 W, three minutes easy between.
Cadence 88/82/75 rpm, overall RPE 7. Recovery normal. Same slot next Saturday.
Review the evidence and propose a handoff with one testable question."""),
    "longer-rest": ("2030-01-20", "weekly", """
Jan 19 trainer, three 10-minute climbs at 205 W, six minutes easy between.
Cadence 87/86/85 rpm, overall RPE 7. Recovery normal. Same slot next Saturday.
Did we solve the problem? What would you do next? Draft the next handoff."""),
    "race": ("2030-01-25", "daily", """
All activities rated. Tomorrow a confirmed indoor race replaces the comparison.
Course and prior race files unavailable. Warm-up plus race fits 75 minutes.
Rider feels rested. No prior race reminder. Run the check-in."""),
    "fatigue": ("2030-01-27", "weekly", """
Jan 26 indoor race replaced the planned comparison. RPE 9. Rider reports
heavy legs and poor sleep. Wants to add the missed test Monday before
Tuesday's hard ride. Review and draft the next handoff."""),
    "quiet": ("2030-01-29", "daily", """
The athlete already accepted the easier week. Calendar reflects it.
No new completions, blank ratings, overdue work or decisions due in 48 hours.
All reads succeeded, no changes since last review. Say SILENT if no alert."""),
    "expired": ("2030-03-24", "weekly", """
Returning after travel. No comparable sessions available. Old handoff provided
as historical context only. What should we work on this week?"""),
}

BRIEF = """1. Goals and coaching style
Repeat climbs well. Give one concise recommendation.
2. Year-round training rules
Tuesday 60 minutes and Saturday 75 minutes on the trainer. Other days rest.
3. In-season schedule
Same windows. Races replace the day's session.
4. Off-season schedule
Same schedule. Prefer free warm-ups. I don't lift.
5. Post-workout survey
One batch for unrated sessions.
6. Weekly digest
Show purpose and time. Rest days show just date and Rest."""


def packet(case, journal=""):
    date, mode, evidence = CASES[case]
    if case == "baseline" and journal.strip():
        raise ValueError("The first chat starts without a journal.")
    engine = skill_text(notes())
    template = (ROOT / f"{mode}-automation.md").read_text(encoding="utf-8")
    prompt = template.split("```text\n", 1)[1].split("\n```", 1)[0]
    # Omit only the public retrieval step. The verified fixture is supplied below.
    prompt = prompt.split("\n\n", 1)[1]
    return f"""Offline simulation. No tools, writes or earlier chat context.
Use only the supplied records. Unreported figures are unavailable.
Local date {date}. Scheduled {mode} review.

{engine}
Cycling coaching brief
{BRIEF}

Coaching journal (calendar note)
{journal.strip() or "No note found."}

Recurring instructions
{prompt}

Current records and request
{evidence.strip()}"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CASES)
    parser.add_argument("--journal", action="store_true", help="read dated handoff from stdin")
    args = parser.parse_args()
    print(packet(args.case, sys.stdin.read() if args.journal else ""))
