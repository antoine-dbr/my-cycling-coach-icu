"""Strict JSON validation; unknown or missing fields never become zero ability."""
from datetime import date
import math
from .parameters import CATEGORIES, POWER_BOUNDS, MAX_BLOCKS, MAX_SEGMENTS, MAX_SESSION_SECONDS


class InputError(ValueError):
    def __init__(self, code, path, message):
        super().__init__(message)
        self.code, self.path = code, path

    def as_dict(self):
        return {"code": self.code, "path": self.path, "message": str(self)}


def require(condition, path, message, code="invalid_input"):
    if not condition:
        raise InputError(code, path, message)


def obj(value, required, optional=(), path="$"):
    require(isinstance(value, dict), path, "Expected an object")
    require(set(required) <= value.keys(), path, "Missing required field", "missing_data")
    require(value.keys() <= set(required) | set(optional), path, "Unknown field")
    return value


def number(value, low, high, path):
    require(type(value) in (int, float), path, "Expected a finite number")
    try:
        finite = math.isfinite(value)
    except OverflowError:
        finite = False
    require(finite, path, "Expected a finite number")
    require(low <= value <= high, path, f"Expected value in [{low}, {high}]")
    return float(value)


def choice(value, choices, path):
    require(isinstance(value, str) and value in choices, path, "Unsupported value")
    return value


def day(value, path):
    require(isinstance(value, str), path, "Expected YYYY-MM-DD")
    try:
        result = date.fromisoformat(value)
    except ValueError:
        raise InputError("invalid_input", path, "Expected YYYY-MM-DD") from None
    require(result.isoformat() == value, path, "Expected YYYY-MM-DD")
    return result


def sequence(value, maximum, path, minimum=0):
    require(isinstance(value, list) and minimum <= len(value) <= maximum, path, "Invalid array length")
    return value


def segment(value, path, recovery=False):
    obj(value, ("seconds", "power_ftp"), path=path)
    return {"seconds": number(value["seconds"], 0 if recovery else 1, MAX_SESSION_SECONDS, path + ".seconds"),
            "power_ftp": number(value["power_ftp"], 0, .79 if recovery else 2, path + ".power_ftp")}


def workout(value, path="$.workout"):
    obj(value, ("category", "blocks"), ("warmup", "cooldown", "ftp_watts"), path)
    category = choice(value["category"], CATEGORIES, path + ".category")
    blocks = []
    count = 0
    for i, raw in enumerate(sequence(value["blocks"], MAX_BLOCKS, path + ".blocks", 1)):
        here = f"{path}.blocks[{i}]"
        obj(raw, ("segments",), ("recovery",), here)
        segs = [segment(s, here + ".segments") for s in sequence(raw["segments"], MAX_SEGMENTS, here, 1)]
        count += len(segs)
        require(count <= MAX_SEGMENTS, here, "Too many segments")
        low, high = POWER_BOUNDS[category]
        require(all(low <= s["power_ftp"] <= high for s in segs), here,
                "Power outside category envelope; split mixed-category work, do not force a score", "unsupported_workout")
        if i < len(value["blocks"]) - 1:
            require("recovery" in raw, here, "Recovery duration and intensity required between blocks", "missing_data")
        rest = segment(raw["recovery"], here + ".recovery", True) if "recovery" in raw else {"seconds": 0., "power_ftp": 0.}
        # Zero-rest splitting is the same sustained interval, including over-under phases.
        if blocks and blocks[-1]["recovery"]["seconds"] == 0:
            blocks[-1]["segments"].extend(segs)
            blocks[-1]["recovery"] = rest
        else:
            blocks.append({"segments": segs, "recovery": rest})
    support = {}
    for key in ("warmup", "cooldown"):
        support[key] = [segment(s, path + "." + key) for s in sequence(value.get(key, []), 100, path + "." + key)]
        require(all(s["power_ftp"] <= .79 for s in support[key]), path + "." + key,
                "Hard primers must be explicit work; mixed-category scoring is unsupported", "unsupported_workout")
    elapsed = sum(s["seconds"] for b in blocks for s in b["segments"]) + sum(b["recovery"]["seconds"] for b in blocks)
    elapsed += sum(s["seconds"] for v in support.values() for s in v)
    require(elapsed <= MAX_SESSION_SECONDS, path, "Session exceeds 12 hours")
    ftp = value.get("ftp_watts")
    if ftp is not None:
        ftp = number(ftp, 1, 1000, path + ".ftp_watts")
    return {"category": category, "blocks": blocks, **support, "ftp_watts": ftp}
