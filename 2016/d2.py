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
    pad = Grid([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    c = Coord2(1, 1)
    code = ""
    for l in file_content:
        for d in l:
            t = c
            match d:
                case "U":
                    t += Vector2.UP
                case "D":
                    t += Vector2.DOWN
                case "R":
                    t += Vector2.RIGHT
                case "L":
                    t += Vector2.LEFT
            if t in pad:
                c = t
        code += str(pad[c])
    return code


def solve_2():
    pad = Grid(
        [
            [None, None, 1, None, None],
            [None, 2, 3, 4, None],
            [5, 6, 7, 8, 9],
            [None, "A", "B", "C", None],
            [None, None, "D", None, None],
        ]
    )
    c = Coord2(0, 2)
    code = ""
    for l in file_content:
        for d in l:
            t = c
            match d:
                case "U":
                    t += Vector2.UP
                case "D":
                    t += Vector2.DOWN
                case "R":
                    t += Vector2.RIGHT
                case "L":
                    t += Vector2.LEFT
            if pad.has_value(t):
                c = t
        code += str(pad[c])
    return code


print(solve_1())
print(solve_2())
