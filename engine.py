"""Contextual triage of existing SARIF results. Does not execute scanners."""
from datetime import date
from collections import defaultdict
from report import decision

LEVEL = {"none": 0, "note": 1, "warning": 2, "error": 3}


def evaluate(data):
    today = date.fromisoformat(data["as_of"])
    groups = defaultdict(list)
    for run in data["sarif"]["runs"]:
        tool = run["tool"]["driver"]["name"]
        for result in run["results"]:
            rule = result["ruleId"]
            canonical = data["aliases"].get(tool + "/" + rule, tool + "/" + rule)
            physical = result["locations"][0]["physicalLocation"]
            path = physical["artifactLocation"]["uri"]
            line = physical["region"]["startLine"]
            if not path or type(line) is not int or line < 1:
                raise ValueError("Missing primary location")
            level = result.get("level", "warning")
            if level not in LEVEL:
                raise ValueError("Unknown severity")
            groups[canonical, path, line].append((tool, level))
    rows = []
    for (rule, path, line), hits in sorted(groups.items()):
        key = f"{rule} {path}:{line}"
        level = max((level for _, level in hits), key=LEVEL.get)
        waiver = data["exceptions"].get(key)
        state, reason = "review", "Needs human triage"
        if waiver and waiver.get("owner") and waiver.get("reason") and today < date.fromisoformat(waiver["expires"]):
            reason = "Time-limited exception still open"
        elif level == "error" or path in data["critical_paths"]:
            state, reason = "hold", "Expired exception" if waiver else "High priority"
        rows.append(decision(state, key, reason, "Verify the underlying behavior and retain a regression test.",
                             data["owners"].get(path, "AppSec"), severity=level, signals=len(hits),
                             sources=sorted(set(tool for tool, _ in hits)), exception=waiver))
    return sorted(rows, key=lambda row: row["status"])
