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


def can_connect(c: Coord2, n: tuple[Coord2, str]):
    nc, nt = n
    v = Vector2(nc - c)
    match nt:  # Neighbor trace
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


def must_connect(c: Coord2, n: tuple[Coord2, str]):
    _, t = n
    if t == ".":
        return False
    return can_connect(c, n)


def get_candidates(c: Coord2, g: Grid[str]) -> set[str]:
    must: list[Vector2] = []
    can: list[Vector2] = []
    for n in g.neighbors(c, diagonal=False):
        nc, _ = n
        v = Vector2(nc - c)
        if must_connect(c, n):
            must.append(v)
        elif can_connect(c, n):
            can.append(v)
    if len(must) > 2:
        raise ValueError("Tile can only connect to 2 other tiles")
    if len(must) + len(can) < 2:
        raise ValueError("Tile must connect to 2 other tiles")

    if len(must) == 2:
        return set(get_trace_from_dirs(must[0], must[1]))
    elif len(must) == 1:
        return {get_trace_from_dirs(must[0], d) for d in can}
    return {
        get_trace_from_dirs(can[i], can[j])
        for i in range(len(can))
        for j in range(i + 1, len(can))
    }


def update_candidates(g):
    candidates: dict[Coord2, set[str]] = {}
    for c, t in g:
        if t == ".":
            candidates[c] = get_candidates(c, g)
    return candidates


def get_trace_from_dirs(d1: Vector2, d2: Vector2):
    dirs = {d1, d2}
    if dirs == {Vector2.DOWN, Vector2.UP}:
        return "|"
    elif dirs == {Vector2.RIGHT, Vector2.LEFT}:
        return "-"
    elif dirs == {Vector2.DOWN, Vector2.RIGHT}:
        return "F"
    elif dirs == {Vector2.DOWN, Vector2.LEFT}:
        return "7"
    elif dirs == {Vector2.UP, Vector2.RIGHT}:
        return "L"
    elif dirs == {Vector2.UP, Vector2.LEFT}:
        return "J"
    raise ValueError("Invalid dirs: ", dirs)


def get_dirs_from_trace(trace: str):
    if trace == "|":
        return {Vector2.DOWN, Vector2.UP}
    elif trace == "-":
        return {Vector2.RIGHT, Vector2.LEFT}
    elif trace == "F":
        return {Vector2.DOWN, Vector2.RIGHT}
    elif trace == "7":
        return {Vector2.DOWN, Vector2.LEFT}
    elif trace == "L":
        return {Vector2.UP, Vector2.RIGHT}
    elif trace == "J":
        return {Vector2.UP, Vector2.LEFT}
    raise ValueError("Invalid trace: ", trace)


def deduce_tile(c: Coord2, nl: list[tuple[Coord2, str]]):
    if len(nl) != 2:
        t = []
        for n in nl:
            if n[1] != ".":
                t.append(n)
        nl = t
        if len(nl) != 2:
            return

    d1, d2 = (Vector2(nc[0] - c) for nc in nl)
    return get_trace_from_dirs(d1, d2)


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


def creates_bad_loop(c: Coord2, cand: str, nc: Coord2, n_cand: str, g: Grid[str]):
    connected = {c, nc}
    prev_c = nc
    cur_c = c
    cur_t = cand
    while len(connected) < len(g):
        s = {cur_c + v for v in get_dirs_from_trace(cur_t)}
        assert len(s) == 2
        s.remove(prev_c)
        next_c = s.pop()
        if next_c == nc:
            return True
        next_t = g[next_c]
        if is_connected((cur_c, cur_t), (next_c, next_t)):
            prev_c = cur_c
            cur_c = next_c
            cur_t = next_t
            connected.add(cur_c)
        else:
            return False
    return False


def is_valid_cand(
    cand: str, c: Coord2, g: Grid[str], candidates: dict[Coord2, set[str]]
):
    for v in get_dirs_from_trace(cand):
        nc = c + v
        if nc in candidates:
            for n_cand in candidates[nc]:
                if is_connected((c, cand), (nc, n_cand)) and not creates_bad_loop(
                    c, cand, nc, n_cand, g
                ):
                    break
            else:
                return False
    return True


def filter_cands(c: Coord2, g: Grid[str], candidates: dict[Coord2, set[str]]):
    cands = candidates[c]

    f_cands = set()
    for cand in cands:
        if is_valid_cand(cand, c, g, candidates):
            f_cands.add(cand)
    if len(f_cands) == 1:
        g[c] = f_cands.pop()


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
        prev_len_cand = -1
        candidates: dict[Coord2, set[str]] = update_candidates(g)
        while len(candidates) != prev_len_cand:
            prev_len_cand = len(candidates)
            for c in candidates:
                filter_cands(c, g, candidates)

            candidates = update_candidates(g)

    return calculate_time(g)


print(solve())
print(solve(True))
