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


def is_square(upper_left: Coord2, upper_right: Coord2, trees: set[Coord2]) -> bool:
    upper_edge = Vector2(upper_right - upper_left)
    side_edge = upper_edge.rotate(True)
    return trees.issuperset({upper_right + side_edge, upper_left + side_edge})


def find_squares(coord: Coord2, trees: set[Coord2], part2=False) -> int:
    tree_set = set()
    for t in trees:
        if (t.y == coord.y or part2) and t.x > coord.x:
            tree_set.add(t)

    c = 0
    for t in tree_set:
        if is_square(coord, t, trees):
            c += 1
    return c


def solve(part2=False):
    c = 0
    g = Grid(fc)

    tree_list = g.find_all("#")
    tree_set = set(g.find_all("#"))

    for tree in tree_list:
        c += find_squares(tree, tree_set, part2)
        tree_set.remove(tree)

    return c


print(solve())
print(solve(True))
