"""Compute a batch summary from the four-column CSV input."""

import csv
import json
from collections import defaultdict
from math import ceil
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            yield row["batch"], int(row["ok"]), int(row["ms"])


def summarize(rows):
    groups = defaultdict(list)
    for batch, ok, ms in rows:
        groups[batch].append((ok, ms))

    report = {}
    for batch, records in sorted(groups.items()):
        times = sorted(ms for ok, ms in records if ok == 1)
        count = len(times)
        rank = ceil(0.9 * count)
        report[batch] = {
            "total": len(records),
            "success": count,
            "failed": len(records) - count,
            "sum_ms": sum(times),
            "max_ms": max(times),
            "p90_ms": times[rank - 1],
        }
    return report


def main():
    import sys

    report = summarize(load_rows(HERE / "input.csv"))
    output = json.dumps(report, indent=2) + "\n"
    sys.stdout.buffer.write(output.encode("utf-8"))


if __name__ == "__main__":
    main()
