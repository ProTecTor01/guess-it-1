#!/usr/bin/env python3
import os
import re
import subprocess
from pathlib import Path


DATA_SETS = ("1", "2", "3")
OPPONENTS = ("big-range", "average", "median", "nic")
REQUIRED_WINS = 2
INTEGER_PREFIX = re.compile(r"^[+-]?\d+")


def run_program(command, data):
    result = subprocess.run(
        command,
        input=data,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return result.stdout


def score(values, output):
    ranges = output.rstrip("\n").splitlines()
    result = 0

    for index, value in enumerate(values):
        if index == 0 or index - 1 >= len(ranges):
            continue

        parts = ranges[index - 1].split()
        if len(parts) < 2:
            continue

        low_match = INTEGER_PREFIX.match(parts[0])
        high_match = INTEGER_PREFIX.match(parts[1])
        if low_match is None or high_match is None:
            continue

        low, high = int(low_match.group(0)), int(high_match.group(0))
        if low <= value <= high:
            result += round(10000000 / (1 + high - low) / (len(values) - 1))

    return result


def main():
    root = Path.cwd()
    data_root = root / "data_sets"

    if not data_root.exists():
        raise SystemExit("Run this script from the official guess-it tester root")

    student = root / "student" / "script.sh"
    if not student.exists():
        raise SystemExit("student/script.sh was not found")

    rows = []

    for data_set in DATA_SETS:
        for file_path in sorted((data_root / data_set).glob("*.txt")):
            data = file_path.read_text()
            values = [int(item) for item in data.split()]

            row = {
                "data": f"Data {data_set}",
                "file": file_path.name,
                "student": score(values, run_program([str(student)], data)),
            }

            for opponent in OPPONENTS:
                row[opponent] = score(values, run_program([str(root / "ai" / opponent)], data))

            rows.append(row)

    headers = ("data", "file", "student", *OPPONENTS)
    widths = {
        header: max(len(header), *(len(str(row[header])) for row in rows))
        for header in headers
    }

    print("  ".join(header.ljust(widths[header]) for header in headers))
    print("  ".join("-" * widths[header] for header in headers))
    for row in rows:
        print("  ".join(str(row[header]).ljust(widths[header]) for header in headers))

    for opponent in OPPONENTS:
        print(f"\nAgainst {opponent}:")
        for data_set in DATA_SETS:
            data_name = f"Data {data_set}"
            subset = [row for row in rows if row["data"] == data_name]
            wins = sum(1 for row in subset if row["student"] > row[opponent])
            status = "PASS" if wins >= REQUIRED_WINS else "FAIL"
            print(
                f"{data_name}: {wins}/{len(subset)} {status} "
                f"(audit requires at least {REQUIRED_WINS}/3)"
            )


if __name__ == "__main__":
    os.environ["LC_ALL"] = "C"
    main()
