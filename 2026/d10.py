import cProfile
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
    a_star_cache,
    cycle_alpha_char,
    cycle_alpha_string,
    floats,
    ints,
    sorted_dict,
)
from aoc_utils.fetch_input import fetch_input

fc: list[str] = fetch_input(__file__)


def solve_region(g: Grid[str]) -> int:
    robots = g.find_all("@")
    shelters = g.find_all("S")
    c = 0
    for i in range(len(robots)):
        c += len(g.a_star(start=robots[i], goal=shelters[i])) - 1

    return c


@cache
def get_heurisitic(
    robots: frozenset[Coord2], shelters: frozenset[Coord2], g: Grid[str]
):
    l = len(robots)
    assert l == len(shelters)
    r = sorted(robots, key=lambda x: x.x)
    s = sorted(shelters, key=lambda x: x.x)
    c = 0
    for i in range(l):
        c = max(c, len(a_star_cache(g, start=r[i], goal=s[i])) - 1)
    return c


def solve_region2(g: Grid[str]):
    robots: set[Coord2] = set(g.find_all("@"))
    frozen_rob = frozenset(robots)
    shelters: frozenset[Coord2] = frozenset(g.find_all("S"))

    to_visit: dict[int, dict[frozenset[Coord2], int]] = defaultdict(dict)
    to_visit[get_heurisitic(frozen_rob, shelters, g)][frozen_rob] = 0

    to_visit_dict = {frozen_rob: get_heurisitic(frozen_rob, shelters, g)}
    visited: dict[frozenset[Coord2], int] = {}

    i = 0
    while robots != shelters:
        if not (to_visit.get(i)):
            i += 1
            print(i)
            continue

        while to_visit[i]:
            cur_robots, s = to_visit[i].popitem()
            visited[cur_robots] = s
            for d in Vector2.all_directions(False):
                new_rob = set()
                for cr in cur_robots:
                    new_loc = cr + d
                    if g[new_loc] == "#":
                        new_rob.add(cr)
                        continue
                    new_rob.add(new_loc)
                if new_rob == shelters:
                    return s + 1
                frozen_rob = frozenset(new_rob)
                min_steps = s + 1 + get_heurisitic(frozen_rob, shelters, g)
                if frozen_rob in visited:
                    continue
                elif (
                    frozen_rob in to_visit_dict
                    and to_visit[to_visit_dict[frozen_rob]][frozen_rob] > min_steps
                ):
                    del to_visit[to_visit_dict[frozen_rob]][frozen_rob]

                to_visit_dict[frozen_rob] = min_steps
                to_visit[min_steps][frozen_rob] = s + 1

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


cProfile.run("solve_2()")
# print(solve_1())
# print(solve_2())
