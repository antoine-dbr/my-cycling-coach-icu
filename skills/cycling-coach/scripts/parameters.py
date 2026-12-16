"""All calibration constants. Changes require an algorithm version bump."""
ALGORITHM_VERSION = "5.0.0-experimental.1"
SCHEMA_VERSION = 1
# category: reference minutes, reference FTP fraction, intensity exponent,
# sustained reference minutes, sustained weight, carryover weight, recovery minutes
CATEGORIES = {
    "endurance": (90, .65, 2, 60, .12, .05, 5),
    "tempo": (50, .82, 4, 20, .30, .12, 4),
    "sweet_spot": (40, .90, 5, 15, .40, .15, 4),
    "threshold": (35, 1.0, 7, 10, .55, .20, 4),
    "vo2_max": (16, 1.15, 4, 3, .30, .35, 3),
    "anaerobic": (5, 1.50, 2, 1, .20, .45, 3),
}
# Guardrails, not universal physiological zones; threshold includes over-unders.
POWER_BOUNDS = {
    "endurance": (.40, .78), "tempo": (.70, .90),
    "sweet_spot": (.82, .97), "threshold": (.80, 1.20),
    "vo2_max": (.85, 1.50), "anaerobic": (1.05, 2.00),
}
SCORE_GAIN = 3.0
VO2_EXCESS_GAIN = 2.0
SUPPORT_POWER_REFERENCE = .65
SUPPORT_REFERENCE_SECONDS = 7200
SUPPORT_CAP = .5
PROGRESSION = {
    "completion_min": .95, "target_ratio_min": .95, "target_ratio_max": 1.05,
    "repeatability_min": .95, "rpe_max": 8, "pair_days": 42,
    "recent_days": 42, "ftp_tolerance": .02,
    "comparable_score_gap": 1.0, "high_evidence_count": 4,
}
BOUNDARIES = {"easy": -1.0, "achievable": .3, "productive": 1.0, "stretch": 2.0}
MAX_INPUT_BYTES = 2_000_000
MAX_HISTORY = 500
MAX_BLOCKS = 200
MAX_SEGMENTS = 1000
MAX_SESSION_SECONDS = 43200
