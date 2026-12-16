# Application Security Orchestrator

**Can two scanner reports become one accountable engineering decision?**

![Sample outcomes](preview.svg)

Read a SARIF 2.1.0 subset. Correlate aliases by exact URI and start line, preserve contributing tools, keep the highest reported severity and evaluate dated exceptions. Four sample signals become three actionable records.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py
python -m unittest discover -v
python run.py --benchmark
```

Open `local/index.html` in a browser. Filter by outcome, search the evidence and expand a decision to see its owner and next action. 

[Example input](examples/input.json) · [Machine-readable output](examples/result.json) · [Decision logic](engine.py) · [Edge cases](test_engine.py)

## What the sample shows

| Subject | Decision | Evidence |
|---|---|---|
| A/R4 lib/format.py:9 | HOLD | Expired exception |
| ACCESS src/report.py:12 | HOLD | High priority |
| C/Dep requirements.txt:3 | REVIEW | Needs human triage |

**Change one assumption.** Remove the explicit alias mapping. The same four signals now produce four records. Change the assessment date to see an expired exception return to review.

## Review boundaries

Supply one repository revision per input. Require one physical location per result. Only the first location is used. Convert SCA data to SARIF before import. No fuzzy matching, multi-revision tracking, suppression handling or automatic false-positive closure. Exceptions never produce a clear result.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input exits nonzero. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

The submitted fixture produced 3 decisions. The local run passed 11 Python tests on Python 3.12.16. The benchmark measured median 0.0079 ms | p95 0.0233 ms across 51 warm evaluations of this small fixture on one shared Linux worker. Timing excludes I/O, rendering and setup. This is a reproducibility check, not a throughput or production claim.

[SARIF 2.1.0](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html) · [Human review exercises](exercises.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
