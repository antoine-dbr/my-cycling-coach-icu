# Synthetic scoring examples

All values and histories here are fictional. Nothing came from a rider's connected records.

- `difficulty.json`: 3 × 8 minutes at 100% FTP, explicit preparation, recovery and cooldown.
- `recommend.json`: two manageable comparable completions, then a proposed 3 × 10; progression 4.0, difficulty 4.6, Productive with favorable context. Set `context.fatigue` to true to demonstrate Ease without changing difficulty.
- `replay.json`: 12 weeks in three simulated blocks, a duration extension and scheduling interruptions; no automatic fitness decay.

Use the [verified runner](../../docs/distribution.md#optional-v5-computation-bundle) after reviewing its code and trusting the candidate manifest. JSON is stdin data, never executable code. The engine writes one JSON result with algorithm version and parameter digest. For quick trusted-development replay, run `python3 -B tests/scoring_cases.py` from the root.

These are structural estimates awaiting athlete calibration. The official connector currently cannot supply restricted figures to this scoring path. Qualitative coaching continues normally.
