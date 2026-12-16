"""Reconstruct demonstrated levels; do not model arbitrary fitness decay."""
from . import models as m
from .difficulty import score_workout
from .parameters import CATEGORIES, PROGRESSION as P, MAX_HISTORY


def evidence(raw, as_of, path):
    m.obj(raw, ("id", "date", "workout", "setting", "comparison_key"),
          ("execution", "rpe", "recovery", "limiter", "recovery_as_prescribed"), path)
    for key in ("id", "comparison_key"):
        m.require(isinstance(raw[key], str) and 1 <= len(raw[key]) <= 100, path + "." + key, "Expected short nonempty string")
    date = m.day(raw["date"], path + ".date")
    m.require(date <= as_of, path + ".date", "Future evidence is not demonstrated performance")
    w = m.workout(raw["workout"], path + ".workout")
    score = score_workout(raw["workout"])
    setting = m.choice(raw["setting"], ("indoor", "outdoor"), path + ".setting")
    rpe = raw.get("rpe")
    if rpe is not None:
        rpe = m.number(rpe, 1, 10, path + ".rpe")
    recovery = m.choice(raw.get("recovery", "unknown"), ("normal", "poor", "unknown"), path + ".recovery")
    limiter = m.choice(raw.get("limiter", "unknown"),
                       ("none", "unknown", "schedule", "equipment", "illness", "injury", "fatigue", "physiological"), path + ".limiter")
    rest_matched = raw.get("recovery_as_prescribed")
    m.require(rest_matched is None or type(rest_matched) is bool, path, "Recovery match must be boolean or null")
    execution = raw.get("execution")
    completion = repeatability = target_min = target_max = actual_kj = None
    if execution is not None:
        segments = [s for b in w["blocks"] for s in b["segments"]]
        m.sequence(execution, len(segments), path + ".execution", len(segments))
        ratios, fractions, actual_kj = [], [], 0.
        for i, (actual, block) in enumerate(zip(execution, segments)):
            here = f"{path}.execution[{i}]"
            m.obj(actual, ("completed_seconds", "mean_power_watts"), path=here)
            duration = block["seconds"]
            seconds = m.number(actual["completed_seconds"], 0, duration, here + ".completed_seconds")
            power = actual["mean_power_watts"]
            fractions.append(seconds / duration)
            if power is None:
                ratios.append(None)
                actual_kj = None
            else:
                power = m.number(power, 0, 3000, here + ".mean_power_watts")
                if actual_kj is not None:
                    actual_kj += seconds * power / 1000
                target = block["power_ftp"]
                ratios.append(None if w["ftp_watts"] is None else power / (target * w["ftp_watts"]))
        completion = min(fractions)  # no average hiding a missed final repeat
        if all(r is not None for r in ratios):
            target_min, target_max = min(ratios), max(ratios)
            repeatability = target_min / target_max if target_max else 0.
    reasons = ["score_saturated"] if score["saturated"] else []
    if completion is None or completion < P["completion_min"]:
        reasons.append("missing_or_partial_completion")
    if target_min is None or not (target_min >= P["target_ratio_min"] and target_max <= P["target_ratio_max"]):
        reasons.append("missing_or_unmatched_power")
    if repeatability is None or repeatability < P["repeatability_min"]:
        reasons.append("missing_or_unstable_execution")
    if rpe is None:
        reasons.append("missing_rpe")
    elif rpe > P["rpe_max"]:
        reasons.append("high_rpe")
    if recovery != "normal":
        reasons.append("recovery_not_confirmed_normal")
    if rest_matched is not True:
        reasons.append("recovery_structure_unmatched")
    if limiter != "none":
        reasons.append("limiter_" + limiter)
    return {"id": raw["id"], "date": date.isoformat(), "category": w["category"],
            "comparison_key": raw["comparison_key"], "setting": setting,
            "difficulty": score["difficulty"], "original_ftp_watts": w["ftp_watts"],
            "prescribed_main_work_kj": score["main_work_kj"],
            "actual_main_work_kj": None if actual_kj is None else round(actual_kj, 3),
            "completion_min": completion, "target_ratio_min": target_min,
            "target_ratio_max": target_max, "repeatability": repeatability,
            "rpe": rpe, "recovery": recovery, "limiter": limiter,
            "eligible_success": not reasons, "reasons": reasons}


def reconstruct(history, as_of, current_ftp_watts, setting):
    date = m.day(as_of, "$.as_of")
    ftp = m.number(current_ftp_watts, 1, 1000, "$.current_ftp_watts")
    m.choice(setting, ("indoor", "outdoor"), "$.setting")
    m.sequence(history, MAX_HISTORY, "$.history")
    rows, seen = [], {}
    for i, raw in enumerate(history):
        row = evidence(raw, date, f"$.history[{i}]")
        if row["id"] in seen:
            m.require(raw == seen[row["id"]], f"$.history[{i}]", "Conflicting duplicate activity", "duplicate_conflict")
            continue
        seen[row["id"]] = raw
        rows.append(row)
    rows.sort(key=lambda r: (r["date"], r["id"]))
    profile = {}
    for category in CATEGORIES:
        all_rows = [r for r in rows if r["category"] == category]
        matched = []
        for row in all_rows:
            anchor = row["original_ftp_watts"]
            row["current_anchor_comparable"] = anchor is not None and abs(anchor / ftp - 1) <= P["ftp_tolerance"]
            row["current_setting_comparable"] = row["setting"] == setting
            if row["current_anchor_comparable"] and row["current_setting_comparable"]:
                matched.append(row)
        successes = [r for r in matched if r["eligible_success"]]
        pairs = []
        for i, a in enumerate(successes):
            for b in successes[i + 1:]:
                gap = (m.day(b["date"], "date") - m.day(a["date"], "date")).days
                if (0 < gap <= P["pair_days"] and a["comparison_key"] == b["comparison_key"]
                        and abs(a["difficulty"] - b["difficulty"]) <= P["comparable_score_gap"]
                        and abs(a["original_ftp_watts"] / b["original_ftp_watts"] - 1) <= P["ftp_tolerance"]):
                    pairs.append((min(a["difficulty"], b["difficulty"]), b["date"], a["id"], b["id"]))
        level = max((p[0] for p in pairs), default=None)
        support = sorted({identifier for p in pairs if p[0] == level for identifier in p[2:]})
        supporting = [r for r in successes if r["id"] in support]
        age = None if not supporting else (date - m.day(max(r["date"] for r in supporting), "date")).days
        recent = {r["date"] for r in supporting if (date - m.day(r["date"], "date")).days <= P["recent_days"]}
        confidence = "unknown" if level is None else "low"
        if len(recent) >= 2:
            confidence = "high" if len(recent) >= P["high_evidence_count"] else "moderate"
        # Repeated matched physiological limits can challenge an old demonstration,
        # but failures above that demonstration do not prove lost fitness.
        last_support = max((r["date"] for r in supporting), default="")
        failures = [r for r in matched if level is not None and r["date"] > last_support
                    and r["difficulty"] <= level and r["limiter"] == "physiological"
                    and r["recovery"] == "normal" and r["completion_min"] is not None
                    and (r["completion_min"] < P["completion_min"] or
                         (r["target_ratio_min"] is not None and r["target_ratio_min"] < P["target_ratio_min"]))]
        challenged = len({r["date"] for r in failures}) >= 2
        if challenged:
            confidence = "low"
        explanation = ["Unknown until two comparable successes on separate dates; level is the highest supported pair's lower difficulty.",
                       "Level describes demonstrated work, not a fitness measurement or permission to build."]
        if age is not None and age > P["recent_days"]:
            explanation.append("Evidence is stale: confidence declines, demonstrated level does not decay. Recheck a familiar dose.")
        if any(not r["current_anchor_comparable"] for r in all_rows):
            explanation.append("FTP changed or was missing: original watts and workload retained; unmatched history cannot establish the current-anchor level.")
        if any(not r["current_setting_comparable"] for r in all_rows):
            explanation.append("Indoor and outdoor evidence are not pooled automatically.")
        if challenged:
            explanation.append("Repeated matched physiological failures challenge current suitability; ease and reassess without asserting lost fitness.")
        profile[category] = {"level": level, "confidence": confidence, "supporting_ids": support,
                             "evidence_age_days": age, "challenged": challenged,
                             "evidence": all_rows, "explanation": explanation}
    return {"as_of": as_of, "current_ftp_watts": ftp, "setting": setting, "profile": profile}
