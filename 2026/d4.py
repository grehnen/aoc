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
    cycle_alpha_char,
    cycle_alpha_string,
    floats,
    ints,
    sorted_dict,
)
from aoc_utils.fetch_input import fetch_input

fc: list[str] = fetch_input(__file__)


def get_instruction_length(b: str) -> int:
    if len(b.replace("?", "")) <= 1:
        return 1

    c_i = defaultdict(list)
    for i, c in enumerate(b):
        if c != "?":
            c_i[c].append(i)

    for mod in range(len(c_i), len(b) + 1):
        success = True
        taken = set()
        for v in c_i.values():
            k_i = set()
            for i in v:
                k_i.add(i % mod)
            if taken.intersection(k_i):
                success = False
                break
            taken.update(k_i)

        if success:
            return mod

    raise ValueError("Bugs in solution for:", b)


def solve_1():
    c = 0
    for l in fc:
        c += get_instruction_length(l)

    return c


def solve_2():
    return get_instruction_length("".join(fc))


print(solve_1())
print(solve_2())
