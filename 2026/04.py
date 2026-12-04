"""
Pattern matching.

Calculate the minimum number of prefix characters that match the rest of the pattern when repeated.

Example:
python3 04.py < 04.txt
"""

import sys


def calc(code: str) -> int:
    n = len(code)
    for m in range(1, n+1):
        log = ["?"] * n
        for i, c in enumerate(code):
            if c == "?":
                continue
            j = i % m
            if log[j] != "?" and log[j] != c:
                break
            log[j] = c
        else:
            return m
    return n



if __name__ == "__main__":
    data = [row.strip() for row in sys.stdin.read().splitlines()]
    print("Q1:", sum(calc(x) for x in data))
    print("Q2:", calc("".join(data)))

