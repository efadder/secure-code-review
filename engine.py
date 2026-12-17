"""Contextual triage of existing SARIF results. Does not execute scanners."""
from datetime import date
from collections import defaultdict
from report import decision

LEVEL = {"none": 0, "note": 1, "warning": 2, "error": 3}


def exception_status(waiver, today):
    if not isinstance(waiver, dict):
        return False, "Invalid exception"
    for field in ("owner", "reason", "expires"):
        value = waiver.get(field)
        if not isinstance(value, str) or not value.strip():
            return False, "Invalid exception"
    try:
        expires = date.fromisoformat(waiver["expires"])
    except ValueError:
        return False, "Invalid exception"
    if today < expires:
        return True, "Time-limited exception still open"
    return False, "Expired exception"


def evaluate(data):
    if data["sarif"]["version"] != "2.1.0":
        raise ValueError("Expected SARIF 2.1.0")
    today = date.fromisoformat(data["as_of"])
    groups = defaultdict(list)
    for run in data["sarif"]["runs"]:
        tool = run["tool"]["driver"]["name"]
        if any(invocation.get("executionSuccessful") is not True
               for invocation in run.get("invocations", [])):
            raise ValueError("Incomplete tool execution. Reconcile scan coverage first")
        for result in run["results"]:
            rule = result["ruleId"]
            canonical = data["aliases"].get(tool + "/" + rule, tool + "/" + rule)
            if len(result["locations"]) != 1:
                raise ValueError("Expected exactly one primary location per result")
            physical = result["locations"][0]["physicalLocation"]
            path = physical["artifactLocation"]["uri"]
            line = physical["region"]["startLine"]
            if (not isinstance(path, str) or path != path.strip()
                    or any(part in ("", ".", "..") for part in path.split("/"))
                    or any(c in path for c in ("\\", ":", "%", "#", "?"))
                    or "uriBaseId" in physical["artifactLocation"]):
                raise ValueError("Supply normalized repository-relative paths")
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
        priority = level == "error" or path in data["critical_paths"]
        current, reason = False, "High priority" if priority else "Needs human triage"
        if key in data["exceptions"]:
            current, reason = exception_status(waiver, today)
        state = "hold" if priority and not current else "review"
        rows.append(decision(state, key, reason, "Verify the underlying behavior and retain a regression test.",
                             data["owners"].get(path, "AppSec"), severity=level, signals=len(hits),
                             sources=sorted(set(tool for tool, _ in hits)), exception=waiver))
    return sorted(rows, key=lambda row: row["status"])
