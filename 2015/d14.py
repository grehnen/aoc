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


class Reindeer:
    speed: int
    burst: int
    rest: int

    def __init__(self, speed, burst, rest) -> None:
        self.speed = speed
        self.burst = burst
        self.rest = rest

    def get_distance_at(self, time):
        cycles: int = time // (self.burst + self.rest)
        remainder = time % (self.burst + self.rest)

        return (cycles * self.burst * self.speed) + (
            min(self.burst, remainder) * self.speed
        )


def solve_1():
    best_distance = 0
    GOAL_TIME = 2503
    for reindeer in file_content:
        speed, burst, rest = ints(reindeer)
        r = Reindeer(speed, burst, rest)

        best_distance = max(best_distance, r.get_distance_at(GOAL_TIME))

    return best_distance


def solve_2():
    scores = {}
    reindeers: dict[str, Reindeer] = {}
    GOAL_TIME = 2503
    for reindeer in file_content:
        speed, burst, rest = ints(reindeer)
        r = Reindeer(speed, burst, rest)

        name = re.findall(r"[A-Z][a-z]+", reindeer)[0]
        scores[name] = 0
        reindeers[name] = r

    for i in range(1, GOAL_TIME + 1):
        best_distance = 0
        best_reindeers = set("")

        for name, reindeer in reindeers.items():
            curr_dist = reindeer.get_distance_at(i)
            if curr_dist == best_distance:
                best_reindeers.add(name)
            elif curr_dist > best_distance:
                best_distance = curr_dist
                best_reindeers = {name}

        for reindeer in best_reindeers:
            scores[reindeer] += 1

    return max(scores.values())


print(solve_1())
print(solve_2())
