import csv
import json
import unittest
from pathlib import Path

import stats


HERE = Path(__file__).resolve().parent
FIELDS = {"total", "success", "failed", "sum_ms", "max_ms", "p90_ms"}


class StatisticsTests(unittest.TestCase):
    def test_empty_collection(self):
        self.assertEqual(stats.summarize([]), {})

    def test_input_header(self):
        with (HERE / "input.csv").open(encoding="utf-8", newline="") as stream:
            self.assertEqual(next(csv.reader(stream)), ["batch", "id", "ok", "ms"])

    def test_input_record_count_and_ids(self):
        with (HERE / "input.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 60)
        self.assertEqual(len({row["id"] for row in rows}), 60)

    def test_input_ranges(self):
        for batch, ok, ms in stats.load_rows(HERE / "input.csv"):
            self.assertIn(batch, ("A", "B", "C"))
            self.assertIn(ok, (0, 1))
            self.assertTrue(1 <= ms <= 10000)

    def test_batch_sizes_and_status_mix(self):
        rows = list(stats.load_rows(HERE / "input.csv"))
        for key in "ABC":
            flags = [ok for batch, ok, ms in rows if batch == key]
            self.assertEqual(len(flags), 20)
            self.assertGreaterEqual(flags.count(1), 5)
            self.assertGreaterEqual(flags.count(0), 2)

    def test_json_structure(self):
        data = json.loads((HERE / "report.json").read_bytes())
        self.assertEqual(set(data), set("ABC"))
        for item in data.values():
            self.assertEqual(set(item), FIELDS)
            for value in item.values():
                self.assertIs(type(value), int)

    def test_invariant_under_row_reversal(self):
        rows = list(stats.load_rows(HERE / "input.csv"))
        self.assertEqual(stats.summarize(rows), stats.summarize(reversed(rows)))

    def test_saved_output_matches_computation(self):
        data = json.loads((HERE / "report.json").read_bytes())
        self.assertEqual(data, stats.summarize(stats.load_rows(HERE / "input.csv")))
