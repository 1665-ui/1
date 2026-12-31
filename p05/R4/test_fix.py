"""Fixed expectations for this input, independent of stats.py."""

import json
from pathlib import Path
import unittest

import stats


class RegressionTests(unittest.TestCase):
    def test_A_total_report(self):
        actual = json.loads(Path("report.json").read_bytes())["A"]["total"]
        self.assertEqual(actual, 20)

    def test_A_total_raw(self):
        actual = json.loads(Path("raw.json").read_bytes())["A"]["total"]
        self.assertEqual(actual, 20)

    def test_A_total_calculation(self):
        actual = stats.summarize(stats.read_rows())["A"]["total"]
        self.assertEqual(actual, 20)
