"""Measures defined for this lab. Inputs are two independent offline evaluations."""


def measures(data, rows):
    return {
        "Findings on hold": sum(r["status"] == "hold" for r in rows),
        "Findings with error severity": sum(r["metrics"]["severity"] == "error" for r in rows),
        "Open time-limited exceptions": sum(
            r["evidence"] == "Time-limited exception still open" for r in rows),
    }


GUIDANCE = (
    "Review critical locations even when severity falls. Keep waiver owners, justification "
    "and expiry visible until the underlying fix is retested."
)


def validate_pair(before, after):
    def scope(data):
        return (data["aliases"], sorted(data["critical_paths"]))

    if scope(before) != scope(after):
        raise ValueError("Keep the aliases and critical paths fixed for this comparison")
