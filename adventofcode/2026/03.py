"""
Find the total number of rectangles in square input.

Example:
uv run python3 03.py < 03.txt
"""

import sys
import time


def Q1(arr: list[list[bool]]) -> int:
    res = 0
    n = len(arr)
    for d in range(1, n):  # Square size d
        for x in range(n - d):
            for y in range(n - d):
                coords = [(y, x), (y, x + d), (y + d, x), (y + d, x + d)]
                cnt = sum(arr[a][b] for a, b in coords)
                res += cnt == 4
    return res


def Q2(arr: list[list[bool]]) -> int:
    res = 0
    n = len(arr)
    for y0 in range(n):
        for x0 in range(n):
            if not arr[y0][x0]:
                continue
            for d in range(1, n + 1):
                # The ranges were added later so I can see how much faster can it get
                # There is still some check with division, but I skipped that
                lo = max(0, x0 + d - (n - 1), y0 + d - (n - 1))
                hi = min(d, n - y0, x0 + d + 1, y0 + d + 1)
                for v1 in range(lo, hi):
                    v2 = d - v1
                    y1, x1 = y0 + v1, x0 + v2
                    y2, x2 = y1 + v2, x1 - v1
                    y3, x3 = y2 - v1, x2 - v2
                    if min(y0, x0, y1, x1, y2, x2, y3, x3) < 0:
                        continue
                    if max(y0, x0, y1, x1, y2, x2, y3, x3) >= n:
                        continue
                    res += int(arr[y0][x0] and arr[y1][x1] and arr[y2][x2] and arr[y3][x3])
    return res


if __name__ == "__main__":
    data = [[x == "#" for x in row.strip()] for row in sys.stdin.read().splitlines()]
    print("Q1:", Q1(data))
    t0 = time.perf_counter()
    print("Q2:", Q2(data))
    print("Time:", time.perf_counter() - t0)
