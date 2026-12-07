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


def solve_1():
    c_d: dict[str, Coord2] = {}
    i = 0
    while len(c_d) < len(fc):
        if "SHOVEL" in c_d:
            return c_d["SHOVEL"]
        i = (i + 1) % len(fc)
        i_l = fc[i]
        n = i_l.split()[0]
        if n in c_d:
            continue

        if "at" in i_l:
            c = ints(i_l)[0], ints(i_l)[1]
            c_d[n] = Coord2(c)

        elif "from" in i_l:
            f = i_l.split()[-1]
            if f not in c_d:
                continue
            c = ints(i_l)[0], ints(i_l)[1]
            c_d[n] = c_d[f] + Vector2(c)

        elif "between" in i_l:
            b1 = i_l.split()[-3]
            b2 = i_l.split()[-1]

            if not (b1 in c_d and b2 in c_d):
                continue

            c1 = c_d[b1]
            c2 = c_d[b2]

            v = (c2 - c1) * 0.5
            c_d[n] = c1 + v


d: dict[str, list[str]] = defaultdict(list)


def get_coord_funky(loc, v):
    if "from" in v:
        f = get_coord(v.split()[0])
        c = ints(v)[0], ints(v)[1]
        return f - c

    if "between" in v:
        l = v.split()[0]
        b1 = v.split()[-3]
        b2 = v.split()[-1]

        mid = get_coord(l)
        c = get_coord(b1 if loc == b2 else b2)

        return (mid - c) + mid


def get_coord(loc: str) -> Coord2:
    if loc not in d:
        for vl in d.values():
            for v in vl:
                if loc in {v.split()[-1], v.split()[-3]}:
                    get_coord_funky(loc, v)

    l = d[loc]
    for c in l:
        if "at" in c:
            return Coord2(ints(c)[0], ints(c)[1])

    for c in l:
        if "from" in c:
            f = get_coord(c.split()[-1])
            c = ints(c)[0], ints(c)[1]
            return f + c

    for c in l:
        if "between" in c:
            b1 = c.split()[-3]
            b2 = c.split()[-1]

            c1 = get_coord(b1)
            c2 = get_coord(b2)

            return ((c2 - c1) * 0.5) + c1
    raise KeyError(loc)


def solve_2():
    for l in fc:
        d[l.split()[0]].append(l)

    return get_coord("X")


print(solve_1())
print(solve_2())
