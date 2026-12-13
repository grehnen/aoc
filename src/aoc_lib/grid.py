from collections.abc import Iterable, Iterator, Sequence
from functools import cache

from aoc_lib.coord2 import Coord2, Vector2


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

    def __repr__(self) -> str:
        return str(self)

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
