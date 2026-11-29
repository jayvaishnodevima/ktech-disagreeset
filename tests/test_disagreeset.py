import unittest

from disagreeset import select


ROWS = [
    {"id": "1", "prompt": "Summarize the refund policy", "a": "30 days", "b": "14 days", "choice": "b", "category": "stale"},
    {"id": "2", "prompt": "Summarize the refund policy", "a": "30 days", "b": "14 days", "choice": "b", "category": "stale"},
    {"id": "3", "prompt": "What is the return window", "a": "30 days", "b": "14 days", "choice": "b", "category": "stale"},
    {"id": "4", "prompt": "Calculate invoice", "a": "10", "b": "100", "choice": "a", "category": "math"},
]


class SelectTests(unittest.TestCase):
    def test_balances_and_deduplicates(self):
        report = select(ROWS, 2)
        self.assertEqual(report["usable_count"], 3)
        self.assertEqual(report["category_counts"], {"math": 1, "stale": 1})
        self.assertEqual(select(ROWS, 2), report)

    def test_invalid_review(self):
        with self.assertRaisesRegex(ValueError, "choice"):
            select([dict(ROWS[0], choice="unknown")], 1)


if __name__ == "__main__":
    unittest.main()
