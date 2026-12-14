import re
from collections import defaultdict
from functools import cmp_to_key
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

file_content: list[str] = fetch_input(__file__)


def compare(a, b) -> int:
    if a[1] == b[1]:
        return 1 if ord(a[0]) > ord(b[0]) else -1
    return 1 if a[1] < b[1] else -1


def is_real_room(r: str):
    n: str = re.findall(r"[a-z\-]+", r)[0]
    n = n.replace("-", "")
    cs = r[-6:-1]

    d = {}
    for ch in set(n):
        d[ch] = n.count(ch)

    t = list(sorted_dict(d, key=cmp_to_key(compare)).items())

    for ch in cs:
        if ch != t.pop(0)[0]:
            return False

    return True


def solve_1():
    count = 0
    for l in file_content:
        if is_real_room(l):
            count += ints(l, True)[0]

    return count


def solve_2():
    for line in file_content:
        n: str = re.findall(r"[a-z\-]+", line)[0]
        n = n.replace("-", " ")
        s = ints(line, True)[0]
        if "north" in cycle_alpha_string(n, s):
            return s


print(solve_1())
print(solve_2())
