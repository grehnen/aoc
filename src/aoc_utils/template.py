import re
from collections import defaultdict
from functools import cache
from heapq import heapify, heappop, heappush
from itertools import permutations
from math import prod
from statistics import median

from aoc_lib import (
    Coord2,
    Coord3,
    Grid,
    Vector2,
    Vector3,
    a_star_cache,
    cycle_alpha_char,
    cycle_alpha_string,
    floats,
    ints,
    parse_nested,
    sorted_dict,
)
from aoc_utils.harness import run


def solve_1(fc: list[str]):
    c = 0

    return c


def solve_2(fc: list[str]):
    c = 0

    return c


run(__file__, solve_1, solve_2)
