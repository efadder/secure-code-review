import unittest
from test_contract import example
from engine import evaluate


class Decisions(unittest.TestCase):

    def test_merge_keeps_max_level(self):
        row = evaluate(example())[1]
        self.assertEqual(row["metrics"]["signals"], 2)
        self.assertEqual(row["metrics"]["severity"], "error")

    def test_expiry_boundary(self):
        d = example()
        self.assertEqual(evaluate(d)[0]["evidence"], "Expired exception")
        d["as_of"] = "2026-08-19"
        self.assertIn("Time-limited exception still open", [r["evidence"] for r in evaluate(d)])

    def test_rule_alias_required(self):
        d = example()
        d["aliases"] = {}
        self.assertEqual(len(evaluate(d)), 4)

    def test_incomplete_waiver_never_downgrades_error(self):
        for field in ("owner", "reason", "expires"):
            d = example()
            waiver = next(iter(d["exceptions"].values()))
            waiver.update(expires="2027-01-01")
            waiver[field] = " "
            row = next(r for r in evaluate(d) if "format.py" in r["subject"])
            self.assertEqual((row["status"], row["evidence"]), ("hold", "Invalid exception"))

    def test_wrong_sarif_version(self):
        d = example()
        d["sarif"]["version"] = "2.0.0"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_no_silent_location_loss(self):
        d = example()
        d["sarif"]["runs"][0]["results"][0]["locations"] *= 2
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_failed_scanner_needs_new_export(self):
        d = example()
        d["sarif"]["runs"][0]["invocations"] = [{"executionSuccessful": False}]
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_ambiguous_relative_path(self):
        d = example()
        loc = d["sarif"]["runs"][0]["results"][0]["locations"][0]["physicalLocation"]
        loc["artifactLocation"]["uri"] = "./src/report.py"
        with self.assertRaises(ValueError):
            evaluate(d)
