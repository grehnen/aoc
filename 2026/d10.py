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
    cycle_alpha_char,
    cycle_alpha_string,
    fetch_input,
    floats,
    ints,
    sorted_dict,
)

fc: list[str] = fetch_input(__file__)


def solve_region(g: Grid[str]) -> int:
    robots = g.find_all("@")
    shelters = g.find_all("S")
    c = 0
    for i in range(len(robots)):
        c += len(g.a_star(start=robots[i], goal=shelters[i])) - 1

    return c


def get_heurisitic(robots: set[Coord2], shelters: set[Coord2], g: Grid[str]):
    l = len(robots)
    assert l == len(shelters)
    r = sorted(robots, key=lambda x: x.x)
    s = sorted(shelters, key=lambda x: x.x)
    c = 0
    for i in range(l):
        c = max(c, len(g.a_star(start=r[i], goal=s[i])) - 1)
    return c


def solve_region2(g: Grid[str]):
    robots: set[Coord2] = set(g.find_all("@"))
    shelters: set[Coord2] = set(g.find_all("S"))

    to_visit: list[tuple[frozenset[Coord2], int, int]] = [
        (frozenset(robots), 0, get_heurisitic(robots, shelters, g))
    ]
    to_visit_set = {frozenset(robots)}
    visited: dict[frozenset[Coord2], int] = {}

    while robots != shelters:
        to_visit = sorted(to_visit, key=lambda x: ((x[1] + x[2]) << 2) + x[1])  # WTF
        cur_robots, i, _ = to_visit.pop(0)
        visited[cur_robots] = i
        for d in Vector2.all_directions(False):
            new_rob = set()
            for cr in cur_robots:
                new_loc = cr + d
                if g[new_loc] == "#":
                    new_rob.add(cr)
                    continue
                new_rob.add(new_loc)
            if new_rob == shelters:
                print(i + 1)
                return i + 1
            frozen_rob = frozenset(new_rob)
            if frozen_rob not in to_visit_set:
                to_visit.append(
                    (frozen_rob, i + 1, get_heurisitic(new_rob, shelters, g))
                )
                to_visit_set.add(frozen_rob)

    raise ValueError("Solution not found")


def get_regions():
    regions: list[Grid[str]] = []
    curr_reg = []
    for l in fc:
        if not l:
            regions.append(Grid(curr_reg))
            curr_reg = []
            continue
        curr_reg.append(l)

    regions.append(Grid(curr_reg))
    return regions


def solve_1():
    regions = get_regions()

    c = 1
    for r in regions:
        c *= solve_region(r)

    return c


def solve_2():
    c = 0
    regions = get_regions()

    c = 1
    for r in regions:
        c *= solve_region2(r)

    return c


print(solve_1())
print(solve_2())
