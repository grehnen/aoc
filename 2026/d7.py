import re
from collections import defaultdict
from itertools import permutations
from math import prod
from statistics import median

import z3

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


def solve_1():
    c_d: dict[str, Coord2] = {}
    i = 0
    while len(c_d) < len(fc):
        if "SHOVEL" in c_d:
            return c_d["SHOVEL"]
        i = (i + 1) % len(fc)
        i_l = fc[i]
        locs = re.findall(r"[A-Z]+", i_l)
        n = locs[0]
        if n in c_d:
            continue

        match len(locs):
            case 1:
                x, y = ints(i_l)
                c_d[n] = Coord2(x, y)

            case 2:
                f = locs[1]
                if f not in c_d:
                    continue
                x, y = ints(i_l)
                c_d[n] = c_d[f] + Vector2(x, y)

            case 3:
                b1 = locs[1]
                b2 = locs[2]
                if not (b1 in c_d and b2 in c_d):
                    continue
                c1 = c_d[b1]
                c2 = c_d[b2]
                v = (c2 - c1) * 0.5
                c_d[n] = c1 + v


def solve_2():
    solver = z3.Solver()  # After trying multiple variants of both recursive and iterative solutions, this feels a bit like giving up
    for line in fc:
        locs = re.findall(r"[A-Z]+", line)
        match len(locs):
            case 1:
                x, y = ints(line)
                c = Coord2(x, y)
                loc0_x = z3.Real(f"{locs[0]}_x")
                loc0_y = z3.Real(f"{locs[0]}_y")
                solver.add(loc0_x == c.x)
                solver.add(loc0_y == c.y)

            case 2:
                x, y = ints(line)
                v = Vector2(x, y)
                loc0_x = z3.Real(f"{locs[0]}_x")
                loc0_y = z3.Real(f"{locs[0]}_y")
                loc1_x = z3.Real(f"{locs[1]}_x")
                loc1_y = z3.Real(f"{locs[1]}_y")
                solver.add(loc0_x == loc1_x + v.x)
                solver.add(loc0_y == loc1_y + v.y)

            case 3:
                loc0_x = z3.Real(f"{locs[0]}_x")
                loc0_y = z3.Real(f"{locs[0]}_y")
                loc1_x = z3.Real(f"{locs[1]}_x")
                loc1_y = z3.Real(f"{locs[1]}_y")
                loc2_x = z3.Real(f"{locs[2]}_x")
                loc2_y = z3.Real(f"{locs[2]}_y")
                solver.add(loc0_x * 2 == (loc2_x + loc1_x))
                solver.add(loc0_y * 2 == (loc2_y + loc1_y))

    solver.check()
    w = "X_x", "X_y"
    return tuple(solver.model().eval(z3.Real(name=s)) for s in w)


print(solve_1())
print(solve_2())
