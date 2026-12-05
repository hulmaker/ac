"""
Product of the 3 most common values and 3 least common values.

Example:
python3 01.py < 01.txt
"""

import sys

data: str = sys.stdin.read()

counts = {}
for row in data.split():
    x = int(row.strip())
    if x:
        counts[x] = counts.get(x, 0) + 1

r = sorted(counts.items(), key=lambda x: x[1], reverse=True)
print("Q1:", r[0][0] *  r[1][0] * r[2][0])
print("Q2:", r[-1][0] *  r[-2][0] * r[-3][0])
