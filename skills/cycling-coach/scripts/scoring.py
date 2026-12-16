"""JSON stdin/stdout interface. Run as a package: python3 -I -m ... via verified runner."""
import hashlib
import json
import sys
from . import models as m
from . import parameters as p
from .difficulty import score_workout
from .progression import reconstruct
from .classification import classify


def metadata():
    params = {k: v for k, v in vars(p).items() if k.isupper()}
    digest = hashlib.sha256(json.dumps(params, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return {"algorithm_version": p.ALGORITHM_VERSION, "schema_version": p.SCHEMA_VERSION,
            "parameters_sha256": digest, "calibration": "experimental"}


def evaluate(request):
    m.obj(request, ("schema_version", "operation", "source"),
          ("workout", "history", "as_of", "current_ftp_watts", "setting", "context", "boundaries", "dates"))
    m.require(type(request["schema_version"]) is int and request["schema_version"] == p.SCHEMA_VERSION,
              "$.schema_version", "Unsupported schema version")
    m.choice(request["source"], ("synthetic", "athlete_direct", "authorized_export", "coach_authored"), "$.source")
    operation = m.choice(request["operation"], ("difficulty", "progression", "recommend", "replay"), "$.operation")
    required = {"difficulty": {"workout"}, "progression": {"history", "as_of", "current_ftp_watts", "setting"},
                "recommend": {"workout", "history", "as_of", "current_ftp_watts", "setting"},
                "replay": {"history", "dates", "current_ftp_watts", "setting"}}[operation]
    allowed = required | ({"context", "boundaries"} if operation == "recommend" else set())
    m.obj(request, required | {"schema_version", "operation", "source"}, allowed)
    if request["source"] == "coach_authored":
        m.require(operation == "difficulty", "$.source", "Authored prescriptions cannot establish athlete performance")
    if operation == "difficulty":
        result = score_workout(request["workout"])
    elif operation == "replay":
        dates = m.sequence(request["dates"], 200, "$.dates", 1)
        for d in dates:
            m.day(d, "$.dates")
        m.require(dates == sorted(set(dates)), "$.dates", "Replay dates must be unique and ordered")
        # Validate all history, including records later than the first replay cutoff.
        reconstruct(request["history"], dates[-1], request["current_ftp_watts"], request["setting"])
        snapshots = [reconstruct([h for h in request["history"] if h["date"] <= d], d,
                                 request["current_ftp_watts"], request["setting"]) for d in dates]
        previous = None
        for snapshot in snapshots:
            changes = {}
            for category, current in snapshot["profile"].items():
                before = None if previous is None else previous["profile"][category]
                old_level = None if before is None else before["level"]
                explanation = "No new supported level; retain unknown or prior demonstration."
                if current["level"] is not None and current["level"] != old_level:
                    explanation = "Repeated comparable successes now support this demonstrated level."
                changes[category] = {"previous_level": old_level, "level": current["level"],
                                     "confidence_changed": before is not None and before["confidence"] != current["confidence"],
                                     "explanation": explanation}
            snapshot["changes"] = changes
            previous = snapshot
        result = {"snapshots": snapshots}
    else:
        progress = reconstruct(request["history"], request["as_of"], request["current_ftp_watts"], request["setting"])
        if operation == "progression":
            result = progress
        else:
            difficulty = score_workout(request["workout"])
            anchor = request["workout"].get("ftp_watts")
            m.require(anchor is not None and anchor == request["current_ftp_watts"], "$.workout.ftp_watts",
                      "Recommendation requires the current FTP anchor")
            result = {"workout": difficulty, "progression": progress,
                      "classification": classify(difficulty, progress, request.get("context"), request.get("boundaries"))}
    return {"ok": True, **metadata(), "result": result}


def respond(request):
    try:
        return evaluate(request)
    except m.InputError as exc:
        return {"ok": False, **metadata(), "error": exc.as_dict()}


def parse(text):
    def pairs(items):
        result = {}
        for key, value in items:
            m.require(key not in result, "$", "Duplicate JSON key", "malformed_json")
            result[key] = value
        return result
    try:
        return json.loads(text, object_pairs_hook=pairs,
                          parse_constant=lambda _: (_ for _ in ()).throw(m.InputError("malformed_json", "$", "Non-finite JSON number")))
    except (ValueError, RecursionError) as exc:
        if isinstance(exc, m.InputError):
            raise
        raise m.InputError("malformed_json", "$", "Invalid JSON") from None


def main():
    try:
        raw = sys.stdin.buffer.read(p.MAX_INPUT_BYTES + 1)
        m.require(len(raw) <= p.MAX_INPUT_BYTES, "$", "Input too large")
        try:
            request = parse(raw.decode("utf-8"))
        except UnicodeError:
            raise m.InputError("malformed_json", "$", "Expected UTF-8") from None
        result = respond(request)
    except m.InputError as exc:
        result = {"ok": False, **metadata(), "error": exc.as_dict()}
    print(json.dumps(result, sort_keys=True, separators=(",", ":"), allow_nan=False))
    return 0 if result["ok"] else 2


if __name__ == "__main__":
    sys.exit(main())
