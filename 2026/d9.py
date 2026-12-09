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


def can_connect(c: Coord2, n: tuple[Coord2, str]):
    nc, t = n
    v = Vector2(nc - c)
    match t:
        case "#":
            return False
        case ".":
            return True
        case "|":
            return v.y
        case "-":
            return v.x
        case "F":
            return v in {Vector2.UP, Vector2.LEFT}
        case "7":
            return v in {Vector2.UP, Vector2.RIGHT}
        case "L":
            return v in {Vector2.DOWN, Vector2.LEFT}
        case "J":
            return v in {Vector2.DOWN, Vector2.RIGHT}


def deduce_tile(c: Coord2, nl: list[tuple[Coord2, str]]):
    if len(nl) != 2:
        t = []
        for n in nl:
            if n[1] != ".":
                t.append(n)
        nl = t
        if len(nl) != 2:
            return

    ncs = {Vector2(nc[0] - c) for nc in nl}
    if ncs == {Vector2.DOWN, Vector2.UP}:
        return "|"
    elif ncs == {Vector2.RIGHT, Vector2.LEFT}:
        return "-"
    elif ncs == {Vector2.DOWN, Vector2.RIGHT}:
        return "F"
    elif ncs == {Vector2.DOWN, Vector2.LEFT}:
        return "7"
    elif ncs == {Vector2.UP, Vector2.RIGHT}:
        return "L"
    elif ncs == {Vector2.UP, Vector2.LEFT}:
        return "J"


def is_connected(s: tuple[Coord2, str], n: tuple[Coord2, str]):
    sc, st = s
    nc, nt = n

    v = Vector2(nc - sc)

    match v:
        case Vector2.UP:
            return st in {"|", "L", "J"} and nt in {"|", "F", "7"}
        case Vector2.DOWN:
            return st in {"|", "F", "7"} and nt in {"|", "L", "J"}
        case Vector2.LEFT:
            return st in {"-", "J", "7"} and nt in {"-", "F", "L"}
        case Vector2.RIGHT:
            return st in {"-", "F", "L"} and nt in {"-", "J", "7"}

    raise ValueError("Compared tiles must me non-diagonal neighbors: ", s, n)


def get_connected(g: Grid[str], c: Coord2, s: set[Coord2]) -> set[Coord2]:
    s.add(c)
    for n in g.neighbors(c, diagonal=False):
        if n[0] in s:
            continue
        if is_connected((c, g[c]), n):
            s.update(get_connected(g, n[0], s))
    return s


def calculate_time(g: Grid[str]):
    vd = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    ms = 0
    for c, t in g:
        if t not in vd:
            continue
        ms += vd[t] * (1 + c.y + c.x * 1000)
    return ms


def solve(b=False):
    g = Grid(fc)
    p_l = -1
    while p_l != g.count("."):
        p_l = g.count(".")
        for c in g.find_all("."):
            nl: list[tuple[Coord2, str]] = []
            for n in g.neighbors(c, diagonal=False):
                if can_connect(c, n):
                    nl.append(n)

            ct: str | None = deduce_tile(c, nl)
            if ct:
                g[c] = ct

    if b:
        complete_sets: list[set[Coord2]] = []
        completed_set_members: set[Coord2] = set()
        for c, _ in g:
            if c in completed_set_members:
                continue
            s = get_connected(g, c, set())
            complete_sets.append(s)
            completed_set_members.update(s)
        print(complete_sets)
        print(len(complete_sets))

    return calculate_time(g)


print(solve())
print(solve(True))
