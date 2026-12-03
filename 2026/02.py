"""
Q1: How much distance a robot travels on a string loop given input program.
Q2: Longest distance the robot can travel if we rearrange instructions in the program.

Example:
python3 02.py < 02.txt
"""

data = input()

INDICES = {c: i for i, c in enumerate("roygbv")}

def distance(program: str | list[str]) -> int:
    pos: int = 0
    res: int = 0
    for c in program:
        dst = INDICES[c]
        res += dst - pos if pos < dst else (6-pos) + dst
        pos = dst
    return res

KEY = {**INDICES, "r": 6}

print("Q1:", distance(data))
print("Q2:", distance(sorted(data, key=lambda x: KEY[x], reverse=True)))
