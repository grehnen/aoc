import re
from collections import defaultdict
from collections.abc import Sequence
from functools import cache
from itertools import permutations
from math import prod
from statistics import median

from aoc_lib import (
    Coord2,
    Coord3,
    Grid,
    Range,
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


def run_instruction(acc, l):
    intl = ints(l)
    match len(intl):
        case 1:
            if " + " in l:
                acc += intl[0]
            if " - " in l:
                acc = intl[0] - acc
        case 2:
            if "<" in l and acc < intl[1]:
                if " + " in l:
                    acc += intl[0]
                if " - " in l:
                    acc = intl[0] - acc
            if ">" in l and acc > intl[1]:
                if " + " in l:
                    acc += intl[0]
                if " - " in l:
                    acc = intl[0] - acc
    return acc


def reverse_instruction(
    acc: Range,
    intl: list[int],
    plus: bool,
    lt: bool,
    gt: bool,
) -> list[Range]:
    cand_acc = acc
    if plus:
        cand_acc = acc - intl[0]
    else:
        cand_acc = intl[0] - acc

    match len(intl):
        case 1:
            return [cand_acc]
        case 2:
            new_list = [acc]
            i1 = intl[1]
            if i1 == 2385:
                print(acc)
            if i1 in cand_acc:
                ca_low, ca_high = cand_acc.split(i1)
                if lt:
                    ca_low.high -= 1
                    if ca_low.is_valid():
                        new_list.append(ca_low)
                if gt:
                    ca_high.low += 1
                    if ca_high.is_valid():
                        new_list.append(ca_high)

            elif (lt and cand_acc.high < i1) or (gt and cand_acc.low > i1):
                new_list.append(cand_acc)
            if gt and intl[1] == 2385 and acc.low == 2385:
                print(new_list)
            return new_list

    raise ValueError("WTF")


def solve_1():
    acc = 2026
    for l in fc:
        acc = run_instruction(acc, l)
    return acc


def solve_2():
    acc = [Range(2026, 2026)]
    for i, l in enumerate(reversed(fc)):
        intl = ints(l)
        plus = " + " in l
        lt = "<" in l
        gt = ">" in l
        new_acc: list[Range] = []
        for a in acc:
            new_acc += reverse_instruction(a, intl, plus, lt, gt)
        acc = Range.merge_range_list(new_acc)
        # Debug
        for r in acc:
            for v in r:
                dacc = v
                for al in fc[-i - 1 :]:
                    print(dacc, "->", run_instruction(dacc, al), al)
                    dacc = run_instruction(dacc, al)
                assert dacc == 2026, (
                    f"{dacc} != 2026, caused by value {v}, resulted from reversing {fc[-i - 1]} (I think)"
                )

    print(sorted(acc, key=lambda x: x.low))
    return sum(len(a) for a in acc)


print(f"Part 1: {solve_1()}")
print(f"Part 2: {solve_2()}")
