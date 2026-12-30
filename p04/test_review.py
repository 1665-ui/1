"""Regression examples specified in the R1 review."""

import unittest
from pathlib import Path

import stats


class ReviewExamples(unittest.TestCase):
    def check_batch(self, batch, expected):
        source = Path(__file__).resolve().parent / "input.csv"
        result = stats.summarize(stats.load_rows(source))
        self.assertEqual(result[batch]["p90_ms"], expected)

    def test_batch_a(self):
        self.check_batch("A", 1631)

    def test_batch_b(self):
        self.check_batch("B", 1939)

    def test_batch_c(self):
        self.check_batch("C", 1700)

    def test_five_successes(self):
        rows = [("A", 1, v) for v in (10, 20, 30, 40, 50)]
        rows.extend([("A", 0, 1000)] * 15)
        self.assertEqual(stats.summarize(rows)["A"]["p90_ms"], 50)
