import os
import re
from collections.abc import Iterable, Iterator, Sequence
from datetime import datetime
from functools import cache
from zoneinfo import ZoneInfo

import requests
from dotenv import load_dotenv

from aoc_lib.coord2 import *
from aoc_lib.coord3 import *
from aoc_lib.grid import *
from aoc_lib.vector2 import *
from aoc_lib.vector3 import *

load_dotenv()


def fetch_input(file_path: str) -> tuple[list[str], function]:
    year, day = get_date(file_path)
    file_dir = os.path.dirname(os.path.abspath(file_path))
    input_dir = os.path.join(file_dir, "input")
    os.makedirs(input_dir, exist_ok=True)
    filename = os.path.join(input_dir, f"d{day}.txt")
    if os.path.exists(filename):
        print(f"{filename} already exists. Skipping fetch.")
        return get_file_content(filename)

    session_cookie = os.getenv("SESSION_COOKIE")
    if not session_cookie:
        raise ValueError("SESSION_COOKIE environment variable is not set")

    cookie = {"session": session_cookie}

    url = f"https://adventofcode.com/{year}/day/{day}/input"

    response = requests.get(url, cookies=cookie)
    response.raise_for_status()

    with open(filename, "w") as file:
        file.write(response.text)

    print(f"Content fetched and saved to {filename}")
    return get_file_content(filename)


def get_date(file: str) -> tuple[int, int]:
    filename = os.path.basename(file)
    day = int(
        "".join(filter(str.isdigit, filename))
        or (
            datetime.now(tz=ZoneInfo("America/New_York")).day
            if datetime.now(tz=ZoneInfo("America/New_York")).day <= 25
            else 1
        )
    )

    directory = os.path.basename(os.path.dirname(file))
    year = int(
        "".join(filter(str.isdigit, directory))
        or (
            datetime.now(tz=ZoneInfo("America/New_York")).year
            if datetime.now(tz=ZoneInfo("America/New_York")).month == 12
            else datetime.now(tz=ZoneInfo("America/New_York")).year - 1
        )
    )
    return year, day


def get_file_content(filename: str) -> list[str]:
    with open(filename, "r") as file:
        return file.read().splitlines()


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


if __name__ == "__main__":
    fetch_input(__file__)
