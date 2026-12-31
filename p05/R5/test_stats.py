import csv
import json
import unittest
from pathlib import Path

import stats


FIELDS = {"total", "success", "failed", "sum_ms", "max_ms", "p90_ms"}


class SummaryTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(stats.summarize([]), {})

    def test_input_schema(self):
        with Path("input.csv").open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            self.assertEqual(reader.fieldnames, ["batch", "id", "ok", "ms"])
            rows = list(reader)
        self.assertEqual(len(rows), 60)
        self.assertTrue(all(row["id"] for row in rows))
        self.assertEqual(len({row["id"] for row in rows}), 60)
        for row in rows:
            self.assertIn(row["batch"], "ABC")
            self.assertIn(row["ok"], {"0", "1"})
            self.assertTrue(1 <= int(row["ms"]) <= 10000)

    def test_batch_sizes(self):
        rows = list(stats.read_rows())
        for key in ("A", "B", "C"):
            flags = [ok for batch, ok, ms in rows if batch == key]
            self.assertEqual(len(flags), 20)
            self.assertGreaterEqual(flags.count(1), 5)
            self.assertGreaterEqual(flags.count(0), 2)

    def test_result_types(self):
        for name in ("raw.json", "report.json"):
            data = json.loads(Path(name).read_bytes())
            self.assertEqual(set(data), {"A", "B", "C"})
            for numbers in data.values():
                self.assertEqual(set(numbers), FIELDS)
                for value in numbers.values():
                    self.assertIs(type(value), int)

    def test_row_order(self):
        rows = list(stats.read_rows())
        self.assertEqual(stats.summarize(rows), stats.summarize(reversed(rows)))

    def test_program_output(self):
        raw = json.loads(Path("raw.json").read_bytes())
        self.assertEqual(stats.summarize(stats.read_rows()), raw)
