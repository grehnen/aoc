import re
from collections import defaultdict
from itertools import permutations
from math import prod
from statistics import median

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

f_c: list[str] = fetch_input(__file__)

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
    for wp in f_c[0]:
        count += distance(l, wp)
        l = w

    return count


def solve_2():
    for c in w[1:]:
        if c in f_c[0]:
            l_w = c
            break

    return len(f_c[0]) * len(w) - (len(w) - w.index(l_w))


print(solve_1())
print(solve_2())
