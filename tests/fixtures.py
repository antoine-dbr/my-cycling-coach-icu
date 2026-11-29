"""Offline cycling fixtures. Recovery and next-week commitments are scenario inputs."""
import json
import math
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEASONS = ("in-season", "off-season")
CASES = ("easy", "typical", "high")
TOTALS = {"rides", "ride_minutes", "distance_m", "elevation_gain_m", "cycling_load"}
MEANS = {"power_w", "speed_m_s", "hr_bpm"}
CHANNELS = MEANS | {"elevation_delta_m"}
RECOVERY = {
    "easy": "A deliberately short week ended with fresh legs. Sleep and perceived effort are back to usual. The coming week has normal availability.",
    "typical": "Usual training week. The key efforts were repeatable and the rider reports normal recovery and sleep. Usual availability continues.",
    "high": "Two ordinarily easy rides felt hard; the rider reports heavy legs and poor sleep for three nights. The first quality opportunity next week is Tuesday.",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def number(value):
    return type(value) in (float, int) and math.isfinite(value)


def validate(case, season):
    require(set(case) == {"schema", "season", "provenance", "summary", "prior", "rides"}, "unexpected fixture fields")
    require(case["schema"] == 1 and case["season"] == season, "fixture header")
    require(case["provenance"] in ("synthetic", "scrubbed_rider"), "fixture source")
    for totals in (case["summary"], case["prior"]):
        require(set(totals) == TOTALS and all(number(x) and x >= 0 for x in totals.values()), "weekly totals")
    require(len(case["rides"]) == case["summary"]["rides"] > 0, "ride count")
    for ride in case["rides"]:
        require({"weekday", "minutes"} <= set(ride) <= {"weekday", "minutes", "means", "series"}, "ride fields")
        require(type(ride["weekday"]) is int and 1 <= ride["weekday"] <= 7 and number(ride["minutes"]) and ride["minutes"] >= 0, "ride timing")
        means = ride.get("means", {})
        require(set(means) <= MEANS and all(number(x) for x in means.values()), "mean channel fields")
        if "series" not in ride:
            continue
        series = ride["series"]
        require({"elapsed_s", "bin_s"} <= set(series) <= CHANNELS | {"elapsed_s", "bin_s"}, "stream fields")
        ticks = series["elapsed_s"]
        require(ticks and ticks[0] == 0 and all(number(x) for x in ticks) and all(a < b for a, b in zip(ticks, ticks[1:])), "elapsed time")
        for name, values in series.items():
            require(len(values) == len(ticks) and all(x is None or number(x) for x in values), "sample alignment")
        require(all(number(x) and x > 0 for x in series["bin_s"]), "bin duration")
        elevations = [v for v in series.get("elevation_delta_m", []) if v is not None]
        require(not elevations or elevations[0] == 0, "elevation must be relative")


def load_case(season, kind):
    path = HERE / "fixtures" / "rider" / f"{season}-{kind}.json"
    data = json.loads(path.read_text())
    validate(data, season)
    return data


def week_view(case, kind):
    # The week agent receives the complete available recordings for its single case.
    monday = date(2030, 6, 3) if case["season"] == "in-season" else date(2030, 1, 7)
    cutoff = monday + timedelta(days=6)
    return {"season": case["season"], "review_week": monday.isoformat(),
            "cutoff": cutoff.isoformat(), "next_monday": (cutoff + timedelta(days=1)).isoformat(),
            "summary": case["summary"], "prior": case["prior"], "rides": case["rides"],
            "recovery_report": RECOVERY[kind], "calendar": "Saturday club ride in season; Tuesday indoor race off season. Both may be eased or skipped for recovery.",
            "library": ["Sweet Spot 4x15", "Indoor VO2 Max 5x5", "Threshold Over-Unders 3x12"],
            "coverage": "cycling_load is reported cycling load. Power-based TSS, eFTP and VO2 max were not supplied. Unreturned streams and ratings are unknown."}
