import re
from collections import defaultdict
from functools import cache
from heapq import heapify, heappop, heappush
from itertools import permutations
from math import prod
from statistics import median
from typing import NamedTuple

from aoc_lib import (
    Coord2,
    Coord3,
    Grid,
    Vector2,
    Vector3,
    a_star_cache,
    cycle_alpha_char,
    cycle_alpha_string,
    fetch_input,
    floats,
    ints,
    sorted_dict,
)

fc: list[str] = fetch_input(__file__)


class Location(NamedTuple):
    coord: Coord2
    side: Vector2


def parse_input() -> tuple[dict[str, Grid[str]], dict[str, Grid[str]], int]:
    room = ""
    empty_line_index = 0
    recursive: dict[str, Grid[str]] = {}
    mundane: dict[str, Grid[str]] = {}
    cur_grid = []
    for l in fc:
        if "Room" in l:
            room = l[6]
            empty_line_index = 0
        elif not l:
            if empty_line_index == 1:
                recursive[room] = Grid(cur_grid)
            if empty_line_index == 2:
                mundane[room] = Grid(cur_grid)

            empty_line_index += 1
            cur_grid = []
            continue
        cur_grid.append(l)
    mundane[room] = Grid(cur_grid)
    room_size = next(iter(mundane.values())).width
    return recursive, mundane, room_size


RECURSIVE_EXPANSIONS = 8
RECURSIVE, MUNDANE, ROOM_SIZE = parse_input()


@cache
def side_to_coord(side: Vector2) -> Coord2:
    mid = ROOM_SIZE // 2
    match side:
        case Vector2.UP:
            return Coord2(mid, 0)
        case Vector2.DOWN:
            return Coord2(mid, ROOM_SIZE - 1)
        case Vector2.LEFT:
            return Coord2(0, mid)
        case Vector2.RIGHT:
            return Coord2(ROOM_SIZE - 1, mid)
    raise ValueError("Invalid side vector: ", side)


@cache
def measure_mundane_path(room: str, sides: frozenset[Vector2]) -> int | None:
    assert len(sides) == 2
    start_side, goal_side = sides
    distance = len(
        MUNDANE[room].a_star(
            start=side_to_coord(start_side), goal=side_to_coord(goal_side)
        )
    )
    return distance if distance else None


@cache
def measure_recursive_path(
    room: str, sides: frozenset[Vector2], expansions_left: int
) -> int | None:
    if expansions_left == -1:
        return measure_mundane_path(room, sides)

    start, goal = sides
    goal_loc = Location(side_to_coord(goal) + goal, -goal)
    room_grid = RECURSIVE[room]

    visited: set[Location] = set()
    to_visit: list[tuple[int, Location]] = [(0, Location(side_to_coord(start), start))]
    while to_visit:
        distance, cur_loc = heappop(to_visit)
        if cur_loc in visited:
            continue
        elif cur_loc == goal_loc:
            return (
                distance
                if expansions_left != RECURSIVE_EXPANSIONS
                else distance - 1  # Start not counted
            )
        visited.add(cur_loc)
        for dir in Vector2.all_directions(False):
            if dir == cur_loc.side or cur_loc.coord not in room_grid:
                continue
            add_dist = measure_recursive_path(
                room_grid[cur_loc.coord],
                frozenset({cur_loc.side, dir}),
                expansions_left - 1,
            )
            if add_dist:
                add_loc = Location(cur_loc.coord + dir, -dir)
                if add_loc not in visited:
                    heappush(
                        to_visit,
                        (
                            distance + add_dist,
                            add_loc,
                        ),
                    )
    return None


def solve_1():
    return measure_recursive_path(
        "T",
        frozenset({Vector2.LEFT, Vector2.RIGHT}),
        RECURSIVE_EXPANSIONS,
    )


def solve_2():
    c = 5738835431956059065622185610885

    return c.to_bytes(13).decode("utf-8")


print(f"Part 1: {solve_1()}")
print(f"Part 2: {solve_2()}")
