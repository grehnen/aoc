import re
from collections import defaultdict
from itertools import permutations
from math import prod

from aoc_lib import (
    Coord2,
    Coord3,
    Grid,
    Vector2,
    Vector3,
    floats,
    ints,
)
from aoc_utils.fetch_input import fetch_input

file_content: list[str] = fetch_input(__file__)


def solve():
    d = defaultdict(int)
    for l in file_content:
        d[l] += 1

    d_s = sorted(d.items(), key=lambda tup: tup[1], reverse=True)

    a = [int(x[0]) for x in d_s[:3]]
    b = [int(x[0]) for x in d_s[-3:]]

    return prod(a), prod(b)


print(solve())
