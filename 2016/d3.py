import re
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

file_content: list[str] = fetch_input(__file__)


def is_valid_tri(x: int, y: int, z: int):
    b = max(x, y, z)
    s1, s2 = min(x, y, z), median([x, y, z])
    return s1 + s2 > b


def solve_1():
    count = 0
    for t in file_content:
        x, y, z = ints(t)
        if is_valid_tri(x, y, z):
            count += 1

    return count


def solve_2():
    count = 0
    for t in range(0, len(file_content), 3):
        for i in range(3):
            x, y, z = [ints(file_content[t + j])[i] for j in range(3)]
            if is_valid_tri(x, y, z):
                count += 1

    return count


print(solve_1())
print(solve_2())
