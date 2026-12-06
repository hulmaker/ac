"""
Given a graph of nodes with connections, the task is to arrange the nodes in a 2d grid.
And then translate the grid so it fits expected coordinates Y.

Example:
python3 06.py < inputs/06.txt
"""

import sys


def exp(g: dict, prev: list[str], curr: list[str]) -> tuple[list[str], list[str]]:
    front = {}
    for i, c in enumerate(curr):
        for f in g[c]:
            if f not in prev:
                # Sorting criterion:
                # lower predecessor index comes first
                # Differentiating corner from non-corner is done by the number of neighbors
                p_id, *_ = front.get(f, (-1, -1, f))
                front[f] = max(p_id, i), -len(g[f]), f
    return curr, [v[-1] for v in sorted(front.values())]


def bfs(g: dict, n: int, begin: list[str]):
    prev, curr = [], begin
    lookup = {}
    d = -1
    while curr:
        d += 1
        delta = max(0, d + 1 - n)  # positive distance from the diagnoal
        for k, c in enumerate(curr):
            lookup[c] = d - k - delta, k + delta  # diagonal, k -> i, j
        prev, curr = exp(g, prev, curr)
    return lookup


def graph(string: str) -> tuple[dict, int]:
    g = {}
    for row in string.splitlines():
        key, _val = row.strip().split("-")
        val = set(_val.split(","))
        g[key] = g.get(key, set()) | val
        for v in val:
            g[v] = g.get(v, set()) | {key}
    n = sum(len(x) == 3 for x in g.values()) // 4 + 2
    return g, n


def translations(n: int):
    tr = lambda i, j: (j, i)  # transpose
    hf = lambda i, j: (i, n - 1 - j)  # horizontal flip
    vf = lambda i, j: (n - 1 - i, j)  # vertical flip
    rot = lambda i, j: tr(*vf(i, j))  # rotate 90 degrees
    return [
        lambda i, j: (i, j),  # identity
        rot,  # rotate 90 degrees
        lambda i, j: rot(*rot(i, j)),  # rotate 180 degrees
        lambda i, j: tr(*hf(i, j)),  # rotate 270 degrees
        hf,  # horizontal flip
        vf,  # vertical flip
        tr,  # transpose
        lambda i, j: tr(*rot(*rot(i, j))),  # anti transpose (other diagonal)
    ]


string = sys.stdin.read()  # expecting mid to be 887

G, N = graph(string)
B = [next(key for key, val in G.items() if len(val) == 2)]
X = ["1", "2", "3"]
Y = ((47, 30), (29, 59), (56, 35))
lookup = bfs(G, N, B)
print("Q1:", next((k for k, v in lookup.items() if v == (N // 2, N // 2))))
for op in translations(N):
    y = tuple(op(*lookup[x]) for x in X)
    oi, oj = Y[0][0] - y[0][0], Y[0][1] - y[0][1]
    y = tuple((i + oi, j + oj) for i, j in y)
    if y == Y:
        i, j = op(*lookup["2026"])
        print(f"Q2: {i + oi},{j + oj}")
