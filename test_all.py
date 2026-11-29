#! /usr/bin/env python3

import sys
import os
from collections import defaultdict 
import test_exit_codes


def print_usage():
    print("""
Usage: ./test_all.py [year] [part]
Tests all days in the given year, or all years, using autotest.py.
""")


if "--help" in sys.argv or "-h" in sys.argv:
    print_usage()
    exit(0)

years = list(range(2015, 2026))
argv = sys.argv[1:]
part = ""

try:
    if len(argv) == 2:
        year, part = argv[:2]
        year = int(year)
        part = int(part)
        assert year >= 2015
        assert part in [1, 2]
        years = [year]
    elif len(argv) == 1:
        x = int(argv[0])
        if x in [1, 2]:
            part = x
        elif x >= 2015:
            years = [x]
        else:
            assert False
except (ValueError, AssertionError):
    print_usage()
    exit(1)

manual_input = [(2018,23), (2019, 8), (2019, 11), (2019, 21), (2019, 25), (2021, 13), (2022, 10),(2024,14)]

curdir = os.path.dirname(sys.argv[0])

no_p1 = [(2019, 13), (2019, 24), (2020, 11), (2021, 23)]

success = 0
fail = []
fail_by_code = defaultdict(list)

for year in years:
    for day in range(1, 26):
        if (year, day) in manual_input:
            continue
        if part == 1 and ((year, day) in no_p1 or day == 25 or (year >= 2025 and day == 12)):
            continue
        if os.path.exists(f"{curdir}/{year}/{day}/sol.py"):
            print(f"\n======== Testing year {year} day {day} ========\n")
            if ex := os.system(f"{curdir}/autotest.py {year} {day} {part} --nointeract"):
                ex = os.waitstatus_to_exitcode(ex)
                fail.append((year, day, ex))
                fail_by_code[ex].append((year, day))
            else:
                success += 1

print("\n\n==========================================\n\n")
print(f"{success} days passed; {fail} failed (total: {len(fail)})")

if fail:
    names_by_code = {}
    for name, c in test_exit_codes.__dict__.items():
        if type(c) == int and "BASE" not in name:
            assert c not in names_by_code
            names_by_code[c] = name

    for code, days in sorted(fail_by_code.items()):
        desc = f" ({names_by_code[code]})" if code in names_by_code else ""
        print(f"Exit code {code}{desc}: {days} (total: {len(days)})")

exit(len(fail))