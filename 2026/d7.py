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


def solve_2():
    s: dict[str, Coord2] = {}
    us = set(fc)
    p = True
    while p:
        p = False
        for c in fc:
            if c not in us:
                continue
            locs = re.findall(r"[A-Z]+", c)

            match len(locs):
                case 1:
                    s[locs[0]] = Coord2(ints(c)[0], ints(c)[1])
                    p = True
                    us.remove(c)

                case 2:
                    if locs[1] in s:
                        s[locs[0]] = s[locs[1]] + Vector2(ints(c)[0], ints(c)[1])
                        p = True
                        us.remove(c)
                    elif locs[0] in s:
                        s[locs[1]] = s[locs[0]] - Vector2(ints(c)[0], ints(c)[1])
                        p = True
                        us.remove(c)

                case 3:
                    mid, l1, l2 = locs
                    if len(set(locs).intersection(s)) == 2:
                        if {l1, l2}.issubset(s):
                            c1 = s[l1]
                            c2 = s[l2]
                            v = (c2 - c1) * 0.5
                            s[mid] = c1 + v

                        elif {mid, l2}.issubset(s):
                            m = s[mid]
                            c2 = s[l2]
                            s[l1] = (m * 2) + c2

                        elif {mid, l1}.issubset(s):
                            m = s[mid]
                            c1 = s[l1]
                            s[l2] = (m * 2) + c1
                        else:
                            raise ValueError("wtf")

                        p = True
                        us.remove(c)
    return s.get("X")


print(solve_1())
print(solve_2())
