import re
from itertools import permutations
from math import prod

from aoc_lib import (
    Coord2,
    Coord3,
    Grid,
    Vector2,
    Vector3,
    floats,
    ints,
)
from aoc_utils.fetch_input import fetch_input

file_content: list[str] = fetch_input(__file__)


def solve(b=False):
    neighbor_dict = {}
    guests = set()
    for line in file_content:
        p, n = re.findall(r"[A-Z][a-z]+", line)
        score = ints(line)[0]
        score *= 1 if "gain" in line else -1
        neighbor_dict[(p, n)] = score
        guests.add(p)

    if b:
        for g in guests:
            neighbor_dict[(g, "me")] = 0
            neighbor_dict[("me", g)] = 0

        guests.add("me")

    best_score = 0
    for arrangement in permutations(guests):
        score = 0
        for i, p in enumerate(arrangement):
            score += (
                neighbor_dict[(p, arrangement[i - 1])]
                + neighbor_dict[(arrangement[i - 1], p)]
            )

        best_score = max(best_score, score)

    return best_score


print(solve())
print(solve(True))
