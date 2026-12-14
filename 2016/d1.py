import re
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


def solve_1():
    v = Vector2(0, 0)
    d = Vector2(0, -1)
    for inst in file_content[0].split(", "):
        d.rotate(inst[0] == "R")
        v += d * ints(inst)[0]

    return v.manhattan_distance()


def solve_2():
    visits = set()
    v = Vector2(0, 0)
    d = Vector2(0, 1)
    for inst in file_content[0].split(", "):
        d.rotate(inst[0] == "R")
        n = ints(inst)[0]
        for _ in range(n):
            v += d
            if v in visits:
                return v.manhattan_distance()
            else:
                visits.add(v)

    return v.manhattan_distance()


print(solve_1())
print(solve_2())
