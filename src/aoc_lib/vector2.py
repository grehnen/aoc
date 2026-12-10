from aoc_lib.coord2 import Coord2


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
