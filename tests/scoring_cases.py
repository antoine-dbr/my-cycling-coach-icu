"""Synthetic-only factory and multi-block historical replay; no live connectors."""
from copy import deepcopy
from datetime import date, timedelta
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills/cycling-coach/scripts"
if "coach_engine" not in sys.modules:
    spec = importlib.util.spec_from_file_location("coach_engine", PACKAGE / "__init__.py", submodule_search_locations=[str(PACKAGE)])
    module = importlib.util.module_from_spec(spec)
    sys.modules["coach_engine"] = module
    spec.loader.exec_module(module)
from coach_engine.scoring import respond


def workout(category="threshold", reps=3, minutes=8, power=1., rest=180, rest_power=.5, over_under=False):
    blocks = []
    for i in range(reps):
        segments = ([{"seconds": 120, "power_ftp": .95}, {"seconds": 60, "power_ftp": 1.1}] * int(minutes / 3)
                    if over_under else [{"seconds": minutes * 60, "power_ftp": power}])
        block = {"segments": segments}
        if i < reps - 1:
            block["recovery"] = {"seconds": rest, "power_ftp": rest_power}
        blocks.append(block)
    return {"category": category, "ftp_watts": 250, "blocks": blocks,
            "warmup": [{"seconds": 600, "power_ftp": .55}],
            "cooldown": [{"seconds": 300, "power_ftp": .45}]}


def activity(identifier, day, w=None, **changes):
    w = deepcopy(w if w is not None else workout())
    row = {"id": identifier, "date": day, "workout": w, "setting": "indoor", "comparison_key": "steady-threshold",
           "rpe": 7, "recovery": "normal", "limiter": "none", "recovery_as_prescribed": True,
           "execution": [{"completed_seconds": s["seconds"], "mean_power_watts": s["power_ftp"] * w["ftp_watts"]}
                         for b in w["blocks"] for s in b["segments"]]}
    row.update(changes)
    return row


def request(operation="difficulty", **values):
    return {"schema_version": 1, "source": "synthetic", "operation": operation, **values}


def progression(history=None, **changes):
    data = request("progression", history=history if history is not None else [activity("a", "2026-01-01"), activity("b", "2026-01-08")],
                   as_of="2026-01-10", current_ftp_watts=250, setting="indoor")
    data.update(changes)
    return data


def ready():
    return {"recovery": "normal", "fatigue": False, "illness": False, "injury": False,
            "race_conflict": False, "commitment_conflict": False, "objective_match": True, "time_available_seconds": 7200}


def corpus():
    rows = []
    for category, power, duration in (("endurance", .65, 60), ("tempo", .82, 15), ("sweet_spot", .90, 12),
                                      ("threshold", 1., 8), ("vo2_max", 1.15, 3), ("anaerobic", 1.5, .5)):
        for reps in (1, 3, 5):
            for recovery in (60, 180, 360):
                rows.append({"name": f"{category}-{reps}x{duration}-r{recovery}", "workout": workout(category, reps, duration, power, recovery)})
    for reps, minutes in ((3, 6), (4, 6), (6, 6), (4, 9), (3, 12), (3, 15), (3, 20)):
        w = workout(reps=reps, minutes=minutes)
        # Exact 1:1 proportion for every duration, including the 20-minute case.
        for block in w["blocks"]:
            block["segments"] = [{"seconds": 30, "power_ftp": p}
                                 for _ in range(minutes) for p in (.95, 1.05)]
        rows.append({"name": f"over-under-{reps}x{minutes}", "workout": w})
    return rows


def replay_request():
    history = []
    start = date(2026, 1, 1)
    # Three 4-week blocks: demonstrate, extend, scheduling interruption/return.
    for week in range(12):
        row = activity(f"synthetic-{week:02}", (start + timedelta(weeks=week)).isoformat(), workout(minutes=8 if week < 4 else 10))
        if week in (8, 9):
            row.update(limiter="schedule", execution=None, rpe=None, recovery="unknown")
        history.append(row)
    return request("replay", history=history, dates=[(start + timedelta(weeks=i)).isoformat() for i in range(12)],
                   current_ftp_watts=250, setting="indoor")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "corpus":
        print(json.dumps(corpus(), indent=2))
    elif len(sys.argv) > 1 and sys.argv[1] == "input":
        print(json.dumps(replay_request(), indent=2))
    else:
        print(json.dumps(respond(replay_request()), indent=2))
