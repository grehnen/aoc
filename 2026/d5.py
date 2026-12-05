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


def press_buttons(
    b1: str,
    b2: str,
    b3: str,
) -> int:
    b_l = [b1, b2, b3]
    c = 0
    for b in b_l:
        c = press_button(b, c)
    return c


def solve_1():
    bu = fc[0]
    bu_l = bu.replace("[", "").replace("]", "").split()
    bu_l.append("")
    v = set()
    for b1 in bu_l:
        for b2 in bu_l:
            for b3 in bu_l:
                v.add(press_buttons(b1, b2, b3))

    return sum(v)


def solve_2():
    bu = fc[0]
    bu_l = bu.replace("[", "").replace("]", "").split()
    vs = {0}
    while True:
        nvs = set()
        for v in vs:
            for b in bu_l:
                nvs.add(press_button(b, v))
        if nvs.difference(vs):
            vs.update(nvs)
        else:
            break

    return sum(vs)


print(solve_1())
print(solve_2())
