# Synthetic Benchmark

This benchmark contains intentionally insecure fixtures for measuring the audit skill against known defects.

Rules:

- every secret-like value is fake and clearly marked as synthetic
- fixtures are for local analysis only, not for deployment
- expected findings live in `benchmark/manifest.json`
- the benchmark is intentionally small so it can remain in CI and in normal repository review

Suggested use:

1. run the skill against one fixture directory
2. compare reported findings with `benchmark/manifest.json`
3. score precision, recall, false positives, and severity calibration manually or with future tooling
