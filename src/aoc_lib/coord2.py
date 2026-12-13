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

    def __lt__(self, other: "Coord2"):
        if self.y == other.y:
            return self.x < other.x
        return self.y < other.y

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
