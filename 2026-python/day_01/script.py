#!/usr/bin/env python3

from collections import Counter
from math import prod

inp = open("input").read().splitlines()
mc, _ = zip(*Counter(map(lambda l: int(l), inp)).most_common())
print(prod(mc[:3]), prod(mc[-3:]))
