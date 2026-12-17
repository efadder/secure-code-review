"""When can an exception change triage?"""
from engine import evaluate
from run import ROOT, parse_input


def compare():
    data = parse_input((ROOT / "examples/input.json").read_bytes())
    key, waiver = next(iter(data["exceptions"].items()))
    for label, changes in [
        ("Complete and current", {"expires": "2026-08-21"}),
        ("Blank justification", {"expires": "2026-08-21", "reason": " "}),
        ("Expiry day", {}),
    ]:
        rows = evaluate(data | {"exceptions": {key: waiver | changes}})
        row = next(r for r in rows if r["subject"] == key)
        yield label, row["status"].upper(), row["evidence"]


def table():
    lines = ["| Exception for lib/format.py | Decision | Evidence |", "|---|---|---|"]
    for row in compare():
        lines.append("| " + " | ".join(map(str, row)) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(table())
