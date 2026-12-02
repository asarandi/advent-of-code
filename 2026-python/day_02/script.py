#!/usr/bin/env python3

from collections import Counter


def get_distance(src: str, dest: str) -> int:
    i, j = "roygbv".index(src), "roygbv".index(dest)
    j = j + 6 if j <= i else j
    return j - i


inp = open("input").read().strip()
prev, a, b, ct = "r", 0, 0, Counter(inp)

for i in range(len(inp)):
    pi = "r" if not i else inp[i - 1]
    a, c, d = a + get_distance(pi, inp[i]), "", 0
    for cc in "roygbv":
        dd = get_distance(prev, cc)
        c, d = (cc, dd) if (0 < ct[cc]) and (d < dd) else (c, d)
    prev, ct[c], b = c, ct[c] - 1, b + d

print(a, b)
