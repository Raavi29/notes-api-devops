#!/usr/bin/env python3
"""
A small Python automation script (the "Python and Bash" topic): parse a web
server access log and print a quick traffic report — total requests, status
code breakdown, and the top paths. Runs with no arguments on a built-in sample,
or pass a log file path.

  python log_report.py                 # uses the built-in sample
  python log_report.py /var/log/access.log
"""
import re
import sys
from collections import Counter

SAMPLE = """127.0.0.1 - - [24/Dec/2026:10:00:01] "GET /notes HTTP/1.1" 200 120
127.0.0.1 - - [24/Dec/2026:10:00:02] "POST /notes HTTP/1.1" 201 48
127.0.0.1 - - [24/Dec/2026:10:00:03] "GET /notes HTTP/1.1" 200 120
10.0.0.5  - - [24/Dec/2026:10:00:04] "GET /health HTTP/1.1" 200 15
10.0.0.5  - - [24/Dec/2026:10:00:05] "GET /missing HTTP/1.1" 404 22
10.0.0.5  - - [24/Dec/2026:10:00:06] "POST /notes HTTP/1.1" 400 30
"""

LINE = re.compile(r'"(?P<method>\w+)\s+(?P<path>\S+)[^"]*"\s+(?P<status>\d{3})')


def parse(lines):
    statuses, paths = Counter(), Counter()
    total = 0
    for line in lines:
        m = LINE.search(line)
        if not m:
            continue
        total += 1
        statuses[m.group("status")] += 1
        paths[m.group("path")] += 1
    return total, statuses, paths


def main(argv=None):
    argv = argv or sys.argv[1:]
    if argv:
        with open(argv[0], encoding="utf-8") as f:
            lines = f.readlines()
    else:
        lines = SAMPLE.strip().splitlines()

    total, statuses, paths = parse(lines)
    print(f"Total requests: {total}")
    print("Status codes:")
    for code, n in sorted(statuses.items()):
        print(f"  {code}: {n}")
    print("Top paths:")
    for path, n in paths.most_common(3):
        print(f"  {path}: {n}")
    # Non-zero exit if there were server errors — handy in a pipeline.
    errors = sum(n for c, n in statuses.items() if c.startswith("5"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
