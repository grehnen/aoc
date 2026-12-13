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


def press_button(b, v) -> int:
    sc = str(v)
    if b == "":
        nv = v
    elif b == "oct":
        nv = int(oct(v)[2:])
    elif b == "bksp":
        nv = int(sc[:-1] if len(sc) > 1 else "0")
    elif "*" in b:
        nv = v * ints(b)[0]
    elif "/" in b:
        nv = v // ints(b)[0]
    elif "->" in b:
        n1, n2 = ints(b)
        nv = int(sc.replace(str(n1), str(n2)))
    else:
        if not v:
            nv = ints(b)[0]
        else:
            nv = int(sc + b)
    return nv if len(str(nv)) <= 4 else v


def solve():
    bu = fc[0]
    bu_l = bu.replace("[", "").replace("]", "").split()
    vs = {0}
    i = 0
    while True:
        nvs = set()
        for v in vs:
            for b in bu_l:
                nvs.add(press_button(b, v))
        if nvs.difference(vs):
            vs.update(nvs)
        else:
            break

        i += 1
        if i == 3:
            part1 = sum(vs)

    return part1, sum(vs)


print(solve())
