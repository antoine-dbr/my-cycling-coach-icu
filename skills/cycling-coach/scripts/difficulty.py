"""Category-specific structural demand, not measured physiology or readiness."""
import math
from . import models
from .parameters import CATEGORIES, SCORE_GAIN, SUPPORT_REFERENCE_SECONDS, SUPPORT_CAP, VO2_EXCESS_GAIN, SUPPORT_POWER_REFERENCE


def intensity(power, category):
    _, reference, exponent, *_ = CATEGORIES[category]
    if category == "anaerobic":
        # Suprathreshold demand proxy, explicitly NOT W' or energy capacity.
        return ((power - 1) / (reference - 1)) ** exponent
    if category == "vo2_max":
        return (power / reference) ** exponent * (1 + VO2_EXCESS_GAIN * max(0, power - 1)) / (1 + VO2_EXCESS_GAIN * (reference - 1))
    return (power / reference) ** exponent


def score_workout(value):
    w = models.workout(value)
    cat = w["category"]
    reference, _, _, sustained_ref, sustained_weight, carry_weight, recovery_ref = CATEGORIES[cat]
    carry = base_total = sustained_total = carry_total = 0.
    factors = []
    for i, block in enumerate(w["blocks"]):
        minutes = sum(s["seconds"] for s in block["segments"]) / 60
        base = sum(s["seconds"] / 60 * intensity(s["power_ftp"], cat) for s in block["segments"]) / reference
        sustained = base * sustained_weight * math.log1p(minutes / sustained_ref)
        fatigue = (base + sustained) * carry_weight * carry / (1 + carry)
        factors.append({"block": i + 1, "work_seconds": minutes * 60,
                        "base_dose": round(base, 6), "sustained_dose": round(sustained, 6),
                        "carryover_dose": round(fatigue, 6)})
        base_total += base
        sustained_total += sustained
        carry_total += fatigue
        rest = block["recovery"]
        # Recovery attenuates only prior work, so cooldown never discounts completed demand.
        carry = (carry + base) * math.exp(-rest["seconds"] / 60 * (1 - rest["power_ftp"]) / recovery_ref)
    support = min(SUPPORT_CAP, sum(s["seconds"] * (s["power_ftp"] / SUPPORT_POWER_REFERENCE) ** 2
                                  for k in ("warmup", "cooldown") for s in w[k]) / SUPPORT_REFERENCE_SECONDS)
    dose = base_total + sustained_total + carry_total + support
    raw_score = 1 + SCORE_GAIN * math.log2(1 + dose)
    score = round(min(10., max(1., raw_score)), 1)
    work_seconds = sum(s["seconds"] for b in w["blocks"] for s in b["segments"])
    elapsed = work_seconds + sum(b["recovery"]["seconds"] for b in w["blocks"]) + sum(s["seconds"] for k in ("warmup", "cooldown") for s in w[k])
    watts = w["ftp_watts"]
    work_kj = None if watts is None else round(sum(s["seconds"] * s["power_ftp"] * watts / 1000 for b in w["blocks"] for s in b["segments"]), 3)
    return {"category": cat, "difficulty": score, "saturated": raw_score >= 10,
            "work_seconds": work_seconds, "elapsed_seconds": elapsed,
            "original_ftp_watts": watts, "main_work_kj": work_kj,
            "factors": {"blocks": factors, "support_dose": round(support, 6), "total_dose": round(dose, 6)},
            "explanation": ["Experimental within-category structural estimate; one decimal is display resolution, not accuracy.",
                            "Intensity and work duration enter once; sustained duration and unrecovered prior work modify that dose.",
                            "Segment intensity retains over-under variability; no separate repetitions, variability or load bonus.",
                            "FTP does not identify individual VO2 kinetics, anaerobic capacity or time to exhaustion."]}
