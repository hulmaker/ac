from functools import reduce, partial


def _ofib(acc: tuple[int, int, int], _) -> tuple[int, int, int]:
    """
    If "O" is odd and "E" is even, the sequence repeats as OOEOOEOOE...
    Meaning we can jump directly over odd numbers, even is always the next
    """
    res, b, a = acc
    if a + b > 4_000_000:
        return res, 0, 0
    return res + a + b, 3*b + 2*a, 2*b + a


def fib(n: int):
    """Fun construction with fold left higher order function."""
    return reduce(_ofib, range(n), (0, 1, 1))

target = 20
for t in range(target):
    print(fib(t))

print("-"*100)
print("Solution:", fib(target)[0])
