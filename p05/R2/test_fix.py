"""Fixed expectations for this input, independent of stats.py."""

import json
from pathlib import Path
import unittest

import stats


class RegressionTests(unittest.TestCase):
    def test_A_sum_ms_report(self):
        actual = json.loads(Path("report.json").read_bytes())["A"]["sum_ms"]
        self.assertEqual(actual, 24170)

    def test_A_sum_ms_raw(self):
        actual = json.loads(Path("raw.json").read_bytes())["A"]["sum_ms"]
        self.assertEqual(actual, 24170)

    def test_A_sum_ms_calculation(self):
        actual = stats.summarize(stats.read_rows())["A"]["sum_ms"]
        self.assertEqual(actual, 24170)

    def test_B_sum_ms_report(self):
        actual = json.loads(Path("report.json").read_bytes())["B"]["sum_ms"]
        self.assertEqual(actual, 35763)

    def test_B_sum_ms_raw(self):
        actual = json.loads(Path("raw.json").read_bytes())["B"]["sum_ms"]
        self.assertEqual(actual, 35763)

    def test_B_sum_ms_calculation(self):
        actual = stats.summarize(stats.read_rows())["B"]["sum_ms"]
        self.assertEqual(actual, 35763)

    def test_C_sum_ms_report(self):
        actual = json.loads(Path("report.json").read_bytes())["C"]["sum_ms"]
        self.assertEqual(actual, 30752)

    def test_C_sum_ms_raw(self):
        actual = json.loads(Path("raw.json").read_bytes())["C"]["sum_ms"]
        self.assertEqual(actual, 30752)

    def test_C_sum_ms_calculation(self):
        actual = stats.summarize(stats.read_rows())["C"]["sum_ms"]
        self.assertEqual(actual, 30752)
