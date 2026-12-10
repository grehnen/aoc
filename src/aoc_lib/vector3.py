from aoc_lib.coord3 import Coord3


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
