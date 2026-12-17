# Application Security Orchestrator

**Can two scanner reports become one accountable engineering decision?**

![Sample outcomes](preview.svg)

Read a SARIF 2.1.0 subset. Correlate aliases by exact URI and start line, preserve contributing tools, keep the highest reported severity and evaluate dated exceptions. Four sample signals become three actionable records.

## Decision experiment

**When can an exception change triage?** The same error stays open in every run. A current exception with a justification routes it to review. An empty justification or reaching the expiry date restores the hold.

| Exception for lib/format.py | Decision | Evidence |
|---|---|---|
| Complete and current | REVIEW | Time-limited exception still open |
| Blank justification | HOLD | Invalid exception |
| Expiry day | HOLD | Expired exception |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py --check
python experiment.py
python -m unittest discover -v
python run.py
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

Only SARIF 2.1.0 with one primary physical location per result is supported. Missing or malformed exception fields cannot lower the priority of an error.

Supply one repository revision per input. Convert SCA data to SARIF before import. No fuzzy matching, multi-revision tracking, suppression handling or automatic false-positive closure. Exceptions never produce a clear result.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[SARIF 2.1.0](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html) · [Human review exercises](exercises.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
