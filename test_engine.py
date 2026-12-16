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
