import re
from collections import defaultdict
from itertools import permutations
from math import prod

from aoc_utils import (
    Coord2,
    Coord3,
    Grid,
    Vector2,
    Vector3,
    fetch_input,
    floats,
    ints,
)

file_content: list[str] = fetch_input(__file__)


def solve_1():
    d = defaultdict(int)
    for l in file_content:
        d[l] += 1

    l = []
    for i, v in d.items():
        if v in {6, 7}:
            l.append(int(i))

    print(l)

    return prod(l)


def solve_2():
    d = defaultdict(int)
    for l in file_content:
        d[l] += 1

    l = []
    for i, v in d.items():
        if v in {1, 2}:
            l.append(int(i))

    print(l)

    return prod(l)


print(solve_1())
print(solve_2())
