import re
from collections import defaultdict
from itertools import permutations
from math import prod
from statistics import median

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

w = "roygbv"


def distance(f, t):
    w = "roygbv"

    f_i = w.index(f)
    t_i = w.index(t)

    if f == t:
        return len(w)
    elif f_i < t_i:
        return t_i - f_i
    else:
        return t_i + len(w) - f_i


def solve_1():
    count = 0
    l = "r"
    for wp in file_content[0]:
        count += distance(l, wp)
        l = w

    return count


def solve_2():
    # assuming there is atleast one orange input
    return len(file_content[0]) * len(w) - (len(w) - 1)


print(solve_1())
print(solve_2())
