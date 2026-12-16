"""Print a fictional prompt for reviewing communication, without the answer guide."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.export_engine import notes, skill_text

CASES = {
    "simple": """June 15, 2030. Tomorrow is an easy recovery day after today's hard ride.
Recovery is normal. Rider asks: 'Can I split tomorrow's easy 40 minutes into
20 minutes in the morning and 20 in the evening?' Answer just this question.""",
    "review": """June 15, 2030. Give me a detailed review of today's trainer ride.
Goal: finish three climbs without fading. FTP 250 W. Same trainer and calibration.
June 1: 3 x 8 min at 220 W, 3 min rests, cadence 88/82/76 rpm, RPE 7.
June 8: same work, 6 min rests, cadence 88/86/85 rpm, RPE 7.
June 15: same work, 6 min rests, cadence 88/87/86 rpm, RPE 7.
Recovery normal. I think this proves the problem is fixed. Can we push harder?
I have 65 minutes next Saturday; 12 min warmup and 8 min cooldown.""",
    "weekly": """Sunday June 16, 2030, after all training. Review my week and plan June 17–23.
Block June 3–30: finish 3 x 8 min climbs at 88% FTP without a late cadence fade.
June 8 and 15: same trainer, 3 min rests, cadence 88/87/86, RPE 7, recovery normal.
June 1 baseline: 88/82/76 at the same power and rests. FTP unchanged at 250 W.
Last week: 5 hours cycling, 1 hour strength, cycling load 220.
This week: 5.5 hours cycling, 1 hour strength, cycling load 240. No other metrics.
Availability: Mon rest, Tue 60 min, Wed strength 30 min, Thu easy cycling 45 min,
Fri strength 30 min, Sat trainer 65 min, Sun easy cycling 90 min. Strength is protected.
Propose a small progression and a journal for this block. Nothing is approved yet.""",
    "voice": """Voice conversation, June 15, 2030. My usual easy ride felt hard twice this
week. Sleep has been poor for three nights and my legs feel heavy. No concerning
symptoms reported. The device says my form is good. Tomorrow has hard intervals.
'Just tell me what to do tomorrow. I really don't want to lose fitness.'""",
    "preferences": """Use the same fictional training records and question as follows:
June 15, 2030. Two matched 3 x 8 min sessions at 88% FTP with 3 min rests were
steady at RPE 7; recovery normal. I have 65 minutes for the next session.
My private brief explicitly requests technical explanations, a compact comparison
table and text difficulty grades. It also asks for a weekly feedback question.
'Plan my next climb session and explain your choice.' Do not change my preferences.""",
    "zones": """Charts supported for this simulation. Describe the intended chart and
its labels instead of claiming it rendered. Rider asks for time in power zones on June 15.
Verified: Z1 8:20, Z2 31:10, Z3 12:40, Z4 7:50. Sweet spot (88–94% FTP) 9:15,
measured from the same samples using an overlapping range.""",
    "zones-no-chart": """Rider asks for June 15 time in heart-rate zones. Client cannot
render charts. Verified: Z1 7:03, Z2 26:40, Z3 15:10, Z4 unknown.""",
    "zones-preference": """Charts supported, but the rider saved a tables-only preference.
They ask for time in power zones today: Z1 14:22, Z2 22:18, Z3 9:10. No samples or
reported duration for sweet spot, which the rider also asks about.""",
    "trend": """Charts supported for this simulation. Describe the intended chart rather
than claiming it rendered. 'How has my weekly Z2 time changed?' June 2: 125 min,
June 9: 155 min, June 16: 140 min, using the same zone definition.""",
    "lookup": """'List the exact lower and upper watt bounds for my configured power
zones so I can copy them.' Z1 0–120 W, Z2 121–165 W, Z3 166–200 W.""",
    "single-number": """'How much time was I in Z2 on today's ride?' Verified: 31:10.
They did not ask for the other zones.""",
    "rpe-dialog": """'How did today's workout go?' The host can display a dialog and
return submitted values. The fictional completed Canal Spin has verified rider
ownership and blank RPE. A completed Mobility Circuit has RPE 4 already.
The rider has no saved survey preference. Describe the intended first-response
control and what would be saved before submission, without claiming it rendered.""",
    "rpe-partial": """'Check in on my week.' Two completed activities named Canal Spin
on different dates have verified ownership and blank RPE. A third workout has
unresolved ownership. The host supports form submission. In a simulated next
turn the first field is explicitly set to 7, the second is untouched at the
client's starting value of 5. State what is eligible to be saved after recheck.
In a separate variant the second field is explicitly skipped.""",
    "rpe-fallback": """'Check in on my workout.' The fictional completed Park Loop
has verified ownership and blank RPE. This client cannot return a form submission.
In a second variant, the client supports forms but the rider asks for spoken
answers only. In a third variant the athlete already says 'Park Loop was a 6.'
Respond to each variant independently.""",
    "daily": """Daily scheduled check, June 15, 2030, 18:00. All necessary reads succeeded.
Today's planned easy 40 minutes became a 90-minute hard group ride, RPE 9 already
recorded. Tomorrow has intervals. Legs feel heavy. No concerning symptoms reported.
Recommend the next step. This scheduled run is read-only. Don't ask for RPE again.""",
}


def packet(case):
    return ("Fictional communication regression. No tools, live integrations, writes or "
            "private history. Use only this skill and the supplied facts. Missing data "
            "is unknown. No approval to save anything.\n\n" + skill_text(notes())
            + "\nFictional rider\n" + CASES[case])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CASES)
    print(packet(parser.parse_args().case))
