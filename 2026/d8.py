import re
from collections import defaultdict
from functools import cache
from itertools import permutations
from math import prod
from statistics import median

from aoc_lib import (
    Coord2,
    Coord3,
    Grid,
    Vector2,
    Vector3,
    cycle_alpha_char,
    cycle_alpha_string,
    floats,
    ints,
    sorted_dict,
)
from aoc_utils.fetch_input import fetch_input

fc: list[str] = fetch_input(__file__)

# 1-indexed seed
seed: str = "X" + re.findall(r"[a-z]+", fc[0])[1]


def solve_1():
    ps = ints(fc[1])[0]
    pl = ints(fc[2])[0]

    p = seed
    i = 1
    while len(p) < ps + pl:
        t_s = ""
        for j in range(i, 2 * i):
            t_s += p[j]
        p += t_s[::-1]

        i += 1

    return p[ps : ps + pl]


@cache
def get_char_for_i(i: int):
    if i == 0:
        raise ValueError("Index 0 should not be used")
    if i < len(seed):
        return seed[i]

    s_l = len(seed)

    # Figure out which step this char was written
    s: float = (-1 + (1 + 8 * (i - s_l)) ** 0.5) / 2  # reverse summation
    step_ceil = int(s) + 1

    # Figure out it's index in that step
    seq_start = int((step_ceil * (step_ceil + 1)) / 2) + s_l - 1  # summation
    seq_i = i - seq_start

    return get_char_for_i(step_ceil - seq_i)


def solve_2():
    ps = ints(fc[1])[0] + 100000000000000
    pl = ints(fc[2])[0]

    p = ""
    for i in range(ps, ps + pl):
        p += get_char_for_i(i)

    return p


print(solve_1())
print(solve_2())
