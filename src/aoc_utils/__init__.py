import os
import re
from collections.abc import Iterable, Iterator, Sequence
from datetime import datetime
from functools import cache
from zoneinfo import ZoneInfo

import requests
from dotenv import load_dotenv

load_dotenv()


def fetch_input(file_path: str) -> list[str]:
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


class Coord2:
    def __init__(self, *args: int | tuple[int, int]):
        if len(args) == 1 and isinstance(args[0], tuple) and len(args[0]) == 2:
            x, y = args[0]
        elif len(args) == 2:
            x, y = args
        else:
            raise TypeError("Coord2() takes either a tuple or two integer arguments")

        if not (isinstance(x, int) and isinstance(y, int)):
            raise TypeError("Coord2() takes either a tuple or two integer arguments")

        self.x: int = x
        self.y: int = y

    def __add__(self, other) -> "Coord2":
        if isinstance(other, Coord2):
            return Coord2(self.x + other.x, self.y + other.y)
        elif (
            isinstance(other, tuple)
            and len(other) == 2
            and all(isinstance(i, int) for i in other)
        ):
            return Coord2(self.x + other[0], self.y + other[1])
        elif isinstance(other, int):
            return Coord2(self.x + other, self.y + other)
        else:
            raise TypeError("Operand must be Coord2 or tuple of two integers")

    def __sub__(self, other) -> "Coord2":
        if isinstance(other, Coord2):
            return Coord2(self.x - other.x, self.y - other.y)
        elif (
            isinstance(other, tuple)
            and len(other) == 2
            and all(isinstance(i, int) for i in other)
        ):
            return Coord2(self.x - other[0], self.y - other[1])
        else:
            raise TypeError("Operand must be Coord2 or tuple of two integers")

    def __mul__(self, other) -> "Coord2":
        return Coord2(int(self.x * other), int(self.y * other))

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Coord2):
            return self.x == other.x and self.y == other.y
        elif isinstance(other, tuple):
            return self.x == other[0] and self.y == other[1]
        return False

    def __repr__(self) -> str:
        return f"({self.x}, {self.y})"

    def __getitem__(self, index: int) -> int:
        return (self.x, self.y)[index]

    def __setitem__(self, index: int, value: int):
        if index == 0:
            self.x = value
        elif index == 1:
            self.y = value
        else:
            raise IndexError("Index out of range")

    def __contains__(self, item):
        return item in (self.x, self.y)

    def __iter__(self):
        return iter((self.x, self.y))

    def __hash__(self):
        return hash((self.x, self.y))

    def __mod__(self, other: "Coord2") -> "Coord2":
        return Coord2(self.x % other.x, self.y % other.y)

    def get_line_to(self, other: "Coord2", overstep=0) -> list["Coord2"]:
        if self.x == other.x:
            step = 1 if self.y < other.y else -1
            start_point = self.y - overstep * step
            end_point = other.y + overstep * step
            return [Coord2(self.x, y) for y in range(start_point, end_point, step)]
        elif self.y == other.y:
            step = 1 if self.x < other.x else -1
            start_point = self.x - overstep * step
            end_point = other.x + overstep * step
            return [Coord2(x, self.y) for x in range(start_point, end_point, step)]
        else:
            raise ValueError("Only horizontal or vertical lines are supported")

    def get_neighbors(self, diagonal=True) -> set["Coord2"]:
        neighbors: set[Coord2] = set()
        for v in Vector2.all_directions(diagonal):
            neighbors.add(self + v)
        return neighbors

    def is_inside_square(
        self, corner_1: "Coord2", corner_2: "Coord2", include_border: bool
    ) -> bool:
        min_x: int = min(corner_1.x, corner_2.x)
        max_x: int = max(corner_1.x, corner_2.x)
        min_y: int = min(corner_1.y, corner_2.y)
        max_y: int = max(corner_1.y, corner_2.y)
        if include_border:
            return (min_x <= self.x <= max_x) and (min_y <= self.y <= max_y)
        return (min_x < self.x < max_x) and (min_y < self.y < max_y)

    @staticmethod
    def get_square_members(
        corner_1: "Coord2", corner_2: "Coord2", include_border: bool
    ) -> set["Coord2"]:
        min_x: int = min(corner_1.x, corner_2.x)
        max_x: int = max(corner_1.x, corner_2.x)
        min_y: int = min(corner_1.y, corner_2.y)
        max_y: int = max(corner_1.y, corner_2.y)

        if include_border:
            max_x += 1
            max_y += 1
        else:
            min_x += 1
            min_y += 1

        return {Coord2(x, y) for x in range(min_x, max_x) for y in range(min_y, max_y)}


class Coord3:
    def __init__(self, *args: int | tuple[int, int, int]):
        if len(args) == 1 and isinstance(args[0], tuple) and len(args[0]) == 3:
            x, y, z = args[0]
        elif len(args) == 3:
            x, y, z = args
        else:
            raise TypeError("Coord3() takes either a tuple or three integer arguments")

        if not (isinstance(x, int) and isinstance(y, int) and isinstance(z, int)):
            raise TypeError("Coord3() takes either a tuple or three integer arguments")

        self.x: int = x
        self.y: int = y
        self.z: int = z

    def __sub__(self, other) -> "Coord3":
        if isinstance(other, Coord3):
            return Coord3(self.x - other.x, self.y - other.y, self.z - other.z)
        elif (
            isinstance(other, tuple)
            and len(other) == 3
            and all(isinstance(i, int) for i in other)
        ):
            return Coord3(self.x - other[0], self.y - other[1], self.z - other[2])
        else:
            raise TypeError("Operand must be Coord3 or tuple of three integers")

    def __iter__(self):
        return iter((self.x, self.y, self.z))

    def __repr__(self) -> str:
        return f"({self.x}, {self.y}, {self.z})"


class Vector2(Coord2):
    RIGHT: "Vector2"
    LEFT: "Vector2"
    DOWN: "Vector2"
    UP: "Vector2"

    def __init__(self, *args: int | tuple[int, int] | Coord2):
        if len(args) == 1 and isinstance(args[0], Coord2):
            self.x, self.y = args[0]
        elif len(args) == 1 and isinstance(args[0], tuple):
            super().__init__(args[0])
        elif len(args) == 2 and isinstance(args[0], int) and isinstance(args[1], int):
            super().__init__(args[0], args[1])
        else:
            raise TypeError("Vector2() takes a Coord2, a tuple, or two integers")

    def manhattan_distance(self) -> int:
        return abs(self.x) + abs(self.y)

    def chebyshev_distance(self) -> int:
        return max(abs(self.x), abs(self.y))

    def euclidean_distance(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5

    def perpendicular(self) -> "Vector2":
        return Vector2(self.y, -self.x)

    def __neg__(self) -> "Vector2":
        return Vector2(-self.x, -self.y)

    def __add__(self, other) -> "Vector2":
        return Vector2(super().__add__(other))

    def rotate(self, turn_right: bool):
        if turn_right:
            self.x, self.y = -self.y, self.x
        else:
            self.x, self.y = self.y, -self.x
        return self

    @staticmethod
    def all_directions(diagonal=True) -> list["Vector2"]:
        directions = [Vector2(0, 1), Vector2(1, 0), Vector2(0, -1), Vector2(-1, 0)]
        if diagonal:
            directions += [
                Vector2(1, 1),
                Vector2(-1, -1),
                Vector2(1, -1),
                Vector2(-1, 1),
            ]
        return directions


# Note: These assumes origo at top-left corner, x increases to the right, y increases downwards.
Vector2.RIGHT = Vector2(1, 0)
Vector2.LEFT = Vector2(-1, 0)
Vector2.DOWN = Vector2(0, 1)
Vector2.UP = Vector2(0, -1)


class Vector3(Coord3):
    def __init__(self, *args: int | tuple[int, int, int] | Coord3) -> None:
        if len(args) == 1 and isinstance(args[0], Coord3):
            self.x, self.y, self.z = args[0]
        elif len(args) == 1 and isinstance(args[0], tuple):
            super().__init__(args[0])
        elif (
            len(args) == 3
            and isinstance(args[0], int)
            and isinstance(args[1], int)
            and isinstance(args[2], int)
        ):
            super().__init__(args[0], args[1], args[2])
        else:
            raise TypeError("Vector2() takes a Coord2, a tuple, or two integers")

    def euclidean_distance(self) -> float:
        return (self.x**2 + self.y**2 + self.z**2) ** 0.5


class Grid[T]:
    DIRECTIONS = (
        (0, 1),
        (1, 0),
        (0, -1),
        (-1, 0),
        (1, 1),
        (-1, -1),
        (1, -1),
        (-1, 1),
    )

    def __init__(self, grid: Iterable[Iterable[T]]):
        self.grid: list[list[T]] = [list(row) for row in grid]
        self.height = len(self.grid)
        self.width = len(self.grid[0])

    def __getitem__(self, pos: Coord2 | tuple[int, int]) -> T:
        x, y = pos
        if not pos in self:
            raise IndexError("Out of bounds")
        return self.grid[y][x]

    def __setitem__(self, pos: Coord2 | tuple[int, int], value: T):
        x, y = pos
        if not pos in self:
            raise IndexError("Out of bounds")
        self.grid[y][x] = value

    def __str__(self) -> str:
        cells = [[str(value) for value in row] for row in self.grid]
        cell_width = max(len(cell) for row in cells for cell in row)
        if cell_width == 1:
            return "\n".join("".join(row) for row in cells)
        return "\n".join(
            " ".join(cell.rjust(cell_width) for cell in row) for row in cells
        )

    def __contains__(self, pos: Coord2 | tuple[int, int]) -> bool:
        x, y = pos
        return 0 <= x < self.width and 0 <= y < self.height

    def __iter__(self) -> Iterator[tuple[Coord2, T]]:
        for y, row in enumerate(self.grid):
            for x, value in enumerate(row):
                yield Coord2(x, y), value

    def __len__(self):
        return self.width * self.height

    def has_value(self, pos: Coord2 | tuple[int, int]) -> bool:
        return pos in self and bool(self[pos])

    @staticmethod
    def filled[V](width: int, height: int, value: V) -> "Grid[V]":
        return Grid([[value] * width for _ in range(height)])

    @staticmethod
    def dots(width: int, height: int) -> "Grid[str]":
        return Grid.filled(width, height, ".")

    def copy(self) -> "Grid[T]":
        return Grid(self.grid)

    def is_in_bounds(self, pos: Coord2 | tuple[int, int]) -> bool:
        return pos in self

    def count(self, value: object) -> int:
        return sum(cell == value for row in self.grid for cell in row)

    def find(self, value: object) -> Coord2:
        """
        Returns the first coordinate where the value is found
        """
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell == value:
                    return Coord2(x, y)
        raise ValueError(f"{value!r} not found")

    def find_all(self, value: object) -> list[Coord2]:
        """
        Returns a list of all coordinates where the value is found
        """
        return [
            Coord2(x, y)
            for y, row in enumerate(self.grid)
            for x, cell in enumerate(row)
            if cell == value
        ]

    def get_value_set(self, ignore: Iterable[object] = ()) -> set[T]:
        value_set = {value for row in self.grid for value in row}
        value_set.difference_update(ignore)
        return value_set

    def transposed(self) -> "Grid[T]":
        return Grid(zip(*self.grid))

    def rotated(self) -> "Grid[T]":
        return Grid(zip(*self.grid[::-1]))

    def neighbors(
        self,
        pos: Coord2,
        diagonal=True,
        distance=1,
        include_self=False,
        include_out_of_bounds=False,
    ) -> list[tuple[Coord2, T]]:
        x, y = pos
        offsets = [
            (dx, dy)
            for dx in range(-distance, distance + 1)
            for dy in range(-distance, distance + 1)
            if dx or dy or include_self
        ]
        if not diagonal:
            offsets = [(dx, dy) for dx, dy in offsets if dx == 0 or dy == 0]
        return [
            (Coord2(x + dx, y + dy), self[x + dx, y + dy])
            for dx, dy in offsets
            if self.is_in_bounds(Coord2(x + dx, y + dy)) or include_out_of_bounds
        ]

    def neighbor_values(
        self, pos: Coord2, diagonal=True, distance=1, include_self=False
    ) -> list[T]:
        return [
            value for _, value in self.neighbors(pos, diagonal, distance, include_self)
        ]

    def get_any_direction_word_count(self, word: Sequence[object]) -> int:
        sum = 0
        first_letter_coords = self.find_all(word[0])
        for coord in first_letter_coords:
            for direction in range(8):
                dx, dy = self.DIRECTIONS[direction]
                valid = True
                for i in range(1, len(word)):
                    x, y = coord
                    if not (
                        self.is_in_bounds(Coord2(x + i * dx, y + i * dy))
                        and self[Coord2(x + i * dx, y + i * dy)] == word[i]
                    ):
                        valid = False
                        break
                if valid:
                    sum += 1
        return sum

    def get_pattern_count(
        self,
        pattern: Sequence[Sequence[object]],
        wildcard: object = "*",
        any_rotation=False,
        v_mirror=False,
        h_mirror=False,
    ) -> int:
        sum = 0
        if any_rotation:
            for _ in range(4):
                sum += self.get_pattern_count(
                    pattern, wildcard, v_mirror=v_mirror, h_mirror=h_mirror
                )
                pattern = list(zip(*pattern[::-1]))
            return sum

        if v_mirror:
            sum += self.get_pattern_count(pattern, wildcard, h_mirror=h_mirror)
            pattern = pattern[::-1]
            sum += self.get_pattern_count(pattern, wildcard, h_mirror=h_mirror)
            return sum

        if h_mirror:
            sum += self.get_pattern_count(pattern, wildcard)
            pattern = [row[::-1] for row in pattern]
            sum += self.get_pattern_count(pattern, wildcard)
            return sum

        first_letter_coords = self.find_all(pattern[0][0])
        for x, y in first_letter_coords:
            valid = True
            for dy, row in enumerate(pattern):
                for dx, pattern_char in enumerate(row):
                    if pattern_char == wildcard:
                        continue
                    elif not (
                        self.is_in_bounds(Coord2(x + dx, y + dy))
                        and self[Coord2(x + dx, y + dy)] == pattern_char
                    ):
                        valid = False
                        break
                if not valid:
                    break
            if valid:
                sum += 1
        return sum

    def a_star(
        self,
        start_marker: object = "S",
        goal_marker: object = "E",
        start: Coord2 | None = None,
        goal: Coord2 | None = None,
        inpassable: object = "#",
    ) -> list[Coord2]:
        if start is None:
            start = self.find(start_marker)
        if goal is None:
            goal = self.find(goal_marker)
        assert start is not None and goal is not None

        directions = Vector2.all_directions(diagonal=False)
        locations: dict[Coord2, int] = {start: 0}
        prev_step: dict[Coord2, Coord2 | None] = {start: None}
        visited: set[Coord2] = set()

        current_location = start
        while current_location != goal:
            for direction in directions:
                new_location = current_location + direction
                if (
                    self.is_in_bounds(new_location)
                    and new_location not in visited
                    and self[new_location] != inpassable
                ):
                    locations[new_location] = locations[current_location] + 1
                    prev_step[new_location] = current_location
            visited.add(current_location)
            del locations[current_location]
            if not locations:
                return []
            current_location = min(
                locations,
                key=lambda k: locations[k] + Vector2(goal - k).manhattan_distance(),
            )

        path = []
        while current_location:
            path.append(current_location)
            current_location = prev_step[current_location]
        path.reverse()
        return path


@cache
def a_star_cache(
    g: Grid,
    start_marker: object = "S",
    goal_marker: object = "E",
    start: Coord2 | None = None,
    goal: Coord2 | None = None,
    inpassable: object = "#",
) -> list[Coord2]:
    return g.a_star(start_marker, goal_marker, start, goal, inpassable)


if __name__ == "__main__":
    fetch_input(__file__)
