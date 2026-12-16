import unittest
from billing import Principal, Invoice, read_label, preview, audit_event


class Review(unittest.TestCase):
    def setUp(self):
        self.read = frozenset({"invoice.read"})
        self.store = {"A": Invoice("north", "A & B <West>", "internal")}
        self.actor = Principal("north", self.read)

    def test_minimal_response(self):
        self.assertEqual(read_label(self.actor, self.store, "A"), "A & B <West>")

    def test_boundaries(self):
        for actor in [Principal("south", self.read), Principal("north", frozenset())]:
            with self.subTest(actor=actor), self.assertRaises(PermissionError):
                read_label(actor, self.store, "A")

    def test_missing(self):
        with self.assertRaisesRegex(PermissionError, "Invoice unavailable"):
            read_label(self.actor, self.store, "B")

    def test_output(self):
        self.assertEqual(preview(self.store["A"].label), "<p>A &amp; B &lt;West&gt;</p>")

    def test_minimal_event(self):
        self.assertEqual(audit_event(False), {"event": "invoice.lookup", "outcome": "denied"})
        with self.assertRaises(TypeError):
            audit_event("yes")
