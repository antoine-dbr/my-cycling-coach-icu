"""Relative challenge and today's suitability are deliberately separate."""
from . import models as m
from .parameters import BOUNDARIES


def classify(difficulty, progression, context=None, boundaries=None):
    m.obj(BOUNDARIES if boundaries is None else boundaries, BOUNDARIES, path="$.boundaries")
    bounds = dict(BOUNDARIES if boundaries is None else boundaries)
    values = [m.number(bounds[k], -9, 9, "$.boundaries." + k) for k in BOUNDARIES]
    m.require(all(a < b for a, b in zip(values, values[1:])), "$.boundaries", "Boundaries must strictly increase")
    category = difficulty["category"]
    state = progression["profile"][category]
    level = state["level"]
    delta = None if level is None else round(difficulty["difficulty"] - level, 1)
    relative = "Insufficient evidence"
    if level is not None and state["confidence"] in ("moderate", "high"):
        relative = next((label for key, label in (("easy", "Easy"), ("achievable", "Achievable"),
                        ("productive", "Productive"), ("stretch", "Stretch")) if delta <= bounds[key]), "Not recommended")
    keys = ("recovery", "fatigue", "illness", "injury", "race_conflict", "commitment_conflict", "objective_match", "time_available_seconds")
    reasons = []
    suitability, decision = relative, "Hold"
    if context is None:
        suitability = "Insufficient evidence"
        reasons.append("Today's recovery, constraints and objective have not been checked.")
    else:
        m.obj(context, keys, path="$.context")
        m.choice(context["recovery"], ("normal", "poor", "unknown"), "$.context.recovery")
        for key in keys[1:-1]:
            m.require(context[key] is None or type(context[key]) is bool, "$.context." + key, "Expected boolean or null")
        available = context["time_available_seconds"]
        if available is not None:
            m.number(available, 0, 86400, "$.context.time_available_seconds")
        if context["illness"] or context["injury"] or context["fatigue"] or context["recovery"] == "poor":
            suitability, decision = "Not recommended", "Ease"
            reasons.append("Recovery, reported fatigue, illness or injury overrides the numerical comparison.")
        elif (context["race_conflict"] or context["commitment_conflict"] or context["objective_match"] is False
              or (available is not None and available < difficulty["elapsed_seconds"])):
            suitability = "Not recommended"
            reasons.append("Proposed dose conflicts with time, protected commitments, race or block objective.")
        elif context["recovery"] == "unknown" or any(context[k] is None for k in keys[1:]):
            suitability = "Insufficient evidence"
            reasons.append("Missing readiness or constraint evidence; a green device cannot fill the gap.")
        elif relative == "Productive":
            decision = "Build"
            reasons.append("A small build is a candidate only; the coach must check one-variable progression and total demand.")
    if state["challenged"]:
        suitability, decision = "Not recommended", "Ease"
        reasons.append("Repeated matched failures warrant reassessment.")
    return {"category": category, "difficulty": difficulty["difficulty"], "progression_level": level,
            "confidence": state["confidence"], "difference": delta, "relative_classification": relative,
            "today_suitability": suitability, "decision": decision, "boundaries": bounds,
            "explanation": reasons + ["Coach makes the final recommendation; this output authorizes no writes."]}
