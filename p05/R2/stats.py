"""Summarize the measurements in input.csv."""

import csv
import json
import sys
from collections import defaultdict
from math import ceil


def read_rows():
    with open("input.csv", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            yield row["batch"], int(row["ok"]), int(row["ms"])


def summarize(rows):
    groups = defaultdict(list)
    for batch, ok, ms in rows:
        groups[batch].append((ok, ms))

    result = {}
    for batch, records in sorted(groups.items()):
        values = sorted(ms for ok, ms in records if ok == 1)
        rank = ceil(0.9 * len(values))
        result[batch] = {
            "total": len(records),
            "success": len(values),
            "failed": sum(ok == 0 for ok, ms in records),
            "sum_ms": sum(ms for ok, ms in records),
            "max_ms": max(values),
            "p90_ms": values[rank - 1],
        }
    return result


if __name__ == "__main__":
    summary = summarize(read_rows())
    sys.stdout.buffer.write((json.dumps(summary, indent=2) + "\n").encode("utf-8"))
