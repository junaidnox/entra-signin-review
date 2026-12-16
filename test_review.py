import json
import unittest
from pathlib import Path
from review import review


class SignIns(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads(Path(__file__).with_name("sample.json").read_text())

    def test_one_application(self):
        results = list(review(reversed(self.rows)))
        self.assertEqual([r["success"] for r in results], ["sign-4"])
        self.assertEqual(len(results[0]["prior_failures"]), 3)

    def test_window_boundary(self):
        self.rows[3]["TimeGenerated"] = "2026-04-10T10:11:00Z"
        self.assertEqual(len(list(review(self.rows))), 1)
        self.rows[3]["TimeGenerated"] = "2026-04-10T10:11:01Z"
        self.assertFalse(list(review(self.rows)))

    def test_duplicate_cannot_raise_count(self):
        self.rows[0] = self.rows[1]
        self.assertFalse(list(review(self.rows)))

    def test_background_event(self):
        self.rows[1]["IsInteractive"] = False
        self.assertFalse(list(review(self.rows)))

    def test_missing_user(self):
        self.rows[1]["UserId"] = ""
        with self.assertRaises(ValueError):
            list(review(self.rows))
