# Application Security Orchestrator

**Can two scanner reports become one accountable engineering decision?**

![Sample outcomes](preview.svg)

Read a SARIF 2.1.0 subset. Correlate aliases by exact URI and start line, preserve contributing tools, keep the highest reported severity and evaluate dated exceptions. Four sample signals become three actionable records.

[Guia em português](GUIA.md) · [Before](examples/input.json) · [Retest](examples/retest.json) · [Measurement code](impact.py)

## Impact and retest

One scanner downgrades its result. The critical path remains on hold. A separate exception is extended and stays under review. No finding is automatically closed.

| Measure | Before | Retest |
|---|---|---|
| Findings on hold | 2 | 1 |
| Findings with error severity | 2 | 1 |
| Open time-limited exceptions | 0 | 1 |

**Decision rule.** Review critical locations even when severity falls. Keep waiver owners, justification and expiry visible until the underlying fix is retested.

Run the following from the repository root with Python 3.11 or later. The core demo uses the standard library and synthetic inputs. No sign-in or package installation is needed.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

Open `local/retest/index.html` to inspect the differences, owners and next actions. The accompanying `comparison.json` contains both input hashes, the measures, the changed records and the complete second evaluation. Hold and review outcomes can be expected in a successful test.

### Repeat with your own scenario

Supply one revision per file and one normalized, repository-relative URI and start line per result. Resolve URI bases before import. Reported scan failures invalidate the review. Absent invocation metadata leaves execution unverified.

Copy both samples to a private working directory. Retain the same identifiers and scope, change one assumption and run the command below from this repository. The paths are examples for files in the ignored `local/` directory.

```sh
python retest.py --before local/before.json --after local/after.json --out local/review
```

Keep aliases and critical paths fixed. Rows match by exact decision subject. A renamed or missing subject requires reconciliation. A changed status alone cannot establish remediation. The command exits 0 after generating a comparison or 2 on an input or execution error. Only consume output from a successful run. Files are replaced individually, so an interrupted run may leave different generations in the folder.

## Decision experiment

**When can an exception change triage?** The same error stays open in every run. A current exception with a justification routes it to review. An empty justification or reaching the expiry date restores the hold.

| Exception for lib/format.py | Decision | Evidence |
|---|---|---|
| Complete and current | REVIEW | Time-limited exception still open |
| Blank justification | HOLD | Invalid exception |
| Expiry day | HOLD | Expired exception |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Inspect a single run

```sh
python experiment.py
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

The input limit is 16 MiB per JSON file. Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[SARIF 2.1.0](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html) · [Human review exercises](exercises.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
