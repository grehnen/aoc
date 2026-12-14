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


def map_connections():
    l_c: dict[int, set[int]] = defaultdict(set)
    for l in fc:
        li = ints(l, True)
        k = li[0]
        v = li[1:]
        l_c[k].update(set(v))
        for vl in v:
            l_c[vl].add(k)
    return l_c


def populate_grid(l_c: dict[int, set[int]], g: Grid[int | None]) -> Grid[int | None]:
    co: set[int] = set()
    ed: set[int] = set()
    fi: set[int] = set()
    for k, v in l_c.items():
        if len(v) == 2:
            co.add(k)
        elif len(v) == 3:
            ed.add(k)
        elif len(v) == 4:
            fi.add(k)
    assert len(co) == 4

    f_co = co.pop()
    pl: set[int] = {f_co}

    coo = Coord2(0, 0)
    vec = Vector2(1, 0)

    g[coo] = f_co

    pre_v = f_co
    while True:
        coo = coo + vec
        cand = l_c[pre_v]
        ed_cand = cand.intersection(ed).difference(pl)
        if ed_cand:
            next = ed_cand.pop()
        else:
            co_cand = cand.intersection(co).difference(pl)
            if co_cand:
                vec.rotate(True)
                next = co_cand.pop()
            else:
                break
        g[coo] = next
        pl.add(next)
        pre_v = next

    for coo, l in g:
        if l:
            continue
        n_v = g.neighbor_values(coo, diagonal=False)

        cand = fi.difference(pl)
        for n in n_v:
            if n is None:
                continue
            cand = cand.intersection(l_c[n])
        assert len(cand) == 1
        v = cand.pop()
        g[coo] = v
        pl.add(v)

    return g


def solve_1():
    l_c = map_connections()

    size = int(len(l_c) ** 0.5)
    mid = size // 2
    g: Grid[int | None] = Grid.filled(size, size, None)

    g = populate_grid(l_c, g)

    return g[mid, mid]


def solve_2():
    l_c = map_connections()

    size = int(len(l_c) ** 0.5)
    g: Grid[int | None] = Grid.filled(size, size, None)

    g = populate_grid(l_c, g)

    d_one = Coord2(47, 30)
    d_two = Coord2(29, 59)
    d_three = Coord2(56, 35)

    while (d_one - d_two != g.find(1) - g.find(2)) or (
        d_one - d_three != g.find(1) - g.find(3)
    ):
        g = g.transposed()
        for _ in range(4):
            g = g.rotated()
            if d_one - d_two == g.find(1) - g.find(2):
                break

    return g.find(2026) - g.find(1) + d_one


print(solve_1())
print(solve_2())
