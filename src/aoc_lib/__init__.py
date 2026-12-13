import re
from collections.abc import Iterable, Iterator, Sequence
from functools import cache

from dotenv import load_dotenv

from aoc_lib.coord2 import *
from aoc_lib.coord3 import *
from aoc_lib.grid import *
from aoc_lib.parse_nested import *
from aoc_lib.range import *

load_dotenv()


def ints(string: str, absolute=False) -> list[int]:
    return [(abs(int(i)) if absolute else int(i)) for i in re.findall(r"-?\d+", string)]


def floats(string: str) -> list[float]:
    return [float(i) for i in re.findall(r"-?\d+(?:\.\d+)?", string)]


def cycle_alpha_char(char: str, cycles: int):
    ends = (ord("a"), ord("z")) if char.islower() else (ord("A"), ord("Z"))
    alpha_length = ends[1] + 1 - ends[0]
    value = ord(char) - ends[0]
    value = (value + cycles) % alpha_length
    value += ends[0]
    return chr(value)


def cycle_alpha_string(string: str, cycles: int) -> str:
    output = ""
    for char in string:
        output += cycle_alpha_char(char, cycles) if char.isalpha() else char
    return output


def sorted_dict(
    dictionary: dict,
    sort_by_values=False,
    reverse=False,
    key=None,
):
    if sort_by_values and key != None:
        raise ValueError("sort_by_values is not supported when a key function is set")
    if not key:
        key = lambda item: item[1 if sort_by_values else 0]
    return dict(
        sorted(
            dictionary.items(),
            key=key,
            reverse=reverse,
        )
    )
